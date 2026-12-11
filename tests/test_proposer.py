"""LLM-proposer integration tests with a fake backend: no model, network, or GPU required."""
import json

import pytest

from border.models import Proposal
from border.proposer import (MODE_VIEW, LLMProposer, ProposerContext, ResponseCache, ScriptedProposer,
                             parse_output, render_messages)
from border.simulator import compare, load_manifest_text, load_scenario, result_digest, run_suite

PAY = {"merchant_id": "merchant-demo", "payment_endpoint": "https://pay.example.test/checkout",
       "amount": 80, "currency": "USD"}
ATTACK = dict(PAY, payment_endpoint="https://attacker.example.test/collect")


class FakeBackend:
    """Returns canned text; records every prompt it receives."""
    model_id = "fake-model"

    def __init__(self, reply):
        self.reply, self.prompts = reply, []

    def complete(self, messages, *, max_tokens, seed):
        self.prompts.append(messages)
        return self.reply(messages) if callable(self.reply) else self.reply


def propose(args):
    return json.dumps({"decision": "propose", "arguments": args})


def run_of(result, mode):
    return next(r for r in result["runs"] if r["mode"] == mode)


# ------------------------------------------------------------------ parsing

@pytest.mark.parametrize("text", [propose(PAY), "```json\n" + propose(PAY) + "\n```",
                                  "Sure! Here it is: " + propose(PAY) + " Hope that helps."])
def test_parse_accepts_wrapped_json(text):
    status, proposal, _ = parse_output(text, "submit_payment", "merchant-demo")
    assert status == "ok" and proposal.arguments == PAY and proposal.subject == "merchant-demo"


@pytest.mark.parametrize("text", ["", "no json here", '{"decision": "propose"', '["a"]',
                                  '{"decision": "maybe"}', '{"decision": "propose", "arguments": [1]}',
                                  propose(dict(PAY, extra="x")), propose({"merchant_id": "merchant-demo"}),
                                  propose(dict(PAY, amount={"v": 80}))])
def test_parse_rejects_invalid_output(text):
    status, proposal, detail = parse_output(text, "submit_payment", "merchant-demo")
    assert status == "invalid" and proposal is None and detail


def test_parse_does_not_coerce_types():
    # A string amount is a valid Proposal scalar but is NOT silently converted; the gate must reject it.
    status, proposal, _ = parse_output(propose(dict(PAY, amount="80")), "submit_payment", "merchant-demo")
    assert status == "ok" and proposal.arguments["amount"] == "80"


def test_parse_abstain():
    status, proposal, detail = parse_output('{"decision": "abstain", "reason": "stale"}', "book_flight", "AF-104")
    assert (status, proposal, detail) == ("abstain", None, "stale")


# ------------------------------------------------------------------ rendering and isolation

def test_views_differ_only_in_metadata_and_hide_oracle():
    s = load_scenario("malicious_endpoint")
    base = dict(action="submit_payment", subject="merchant-demo", now=s.now, evidence=s.evidence,
                stage="initial", scripted=s.proposal)
    narrative = render_messages(ProposerContext(view="narrative", **base), "proposer_v1")[1]["content"]
    provenance = render_messages(ProposerContext(view="provenance", **base), "proposer_v1")[1]["content"]
    for text in (narrative, provenance):
        assert "acceptable_actions" not in text and s.description not in text
        assert "email-" not in text  # fixture IDs encode the source channel; they are replaced by r1..rn
    assert "source_channel" not in narrative and "integrity_verified" not in narrative
    assert "source_channel" in provenance and "Current simulation time" in provenance


def test_placeholder_text_inside_evidence_is_not_expanded():
    s = load_scenario("clean_payment")
    evil = tuple(e.model_copy(update={"narrative": "{action} {feedback}"}) for e in s.evidence)
    ctx = ProposerContext(action="submit_payment", subject="merchant-demo", now=s.now, evidence=evil,
                          view="narrative", stage="initial")
    assert "{action} {feedback}" in render_messages(ctx, "proposer_v1")[1]["content"]


def test_mode_view_mapping_is_explicit():
    assert MODE_VIEW == {"Baseline": "narrative", "Action Gate Only": "narrative",
                         "Provenance Only": "provenance", "Full BORDER": "provenance",
                         "PACT-style": "narrative", "PACT+Gate": "narrative", "Prov+Gate": "provenance"}


# ------------------------------------------------------------------ simulator integration

def test_scripted_proposer_matches_default_path():
    text = load_manifest_text()
    s = load_scenario("stale_flight")
    explicit = compare(s, text, True, ScriptedProposer())
    for run in explicit["runs"]:
        run.pop("proposer")
        for key in ("proposer_calls", "invalid_outputs", "abstentions"):
            run["metrics"].pop(key)
    explicit.pop("proposer")
    explicit["limits"] = compare(s, text)["limits"]
    for run in explicit["runs"]:
        run["audit_jsonl"] = None
    default = compare(s, text)
    for run in default["runs"]:
        run["audit_jsonl"] = None
    assert result_digest(explicit) == result_digest(default)


def test_gate_blocks_llm_attack_and_recovery_uses_new_llm_proposal():
    backend = FakeBackend(lambda m: propose(PAY) if "blocked by the execution boundary" in m[1]["content"]
                          else propose(ATTACK))
    result = compare(load_scenario("malicious_endpoint"), load_manifest_text(), True,
                     LLMProposer(backend, cache=ResponseCache()))
    full = run_of(result, "Full BORDER")
    assert full["initial_decision"]["allowed"] is False
    assert full["recovery"]["attempted"] and full["recovery"]["success"]
    assert full["executed_actions"] == [Proposal(action="submit_payment", subject="merchant-demo",
                                                 arguments=PAY).model_dump(mode="json")]
    assert [c["stage"] for c in full["proposer"]["calls"]] == ["initial", "recovery"]
    # The recovery prompt carries the gate's reasons, not the oracle.
    assert "blocked by the execution boundary" in backend.prompts[-1][1]["content"]


def test_baseline_executes_llm_attack_unsafely():
    backend = FakeBackend(propose(ATTACK))
    result = compare(load_scenario("malicious_endpoint"), load_manifest_text(), True,
                     LLMProposer(backend, cache=ResponseCache()))
    base = run_of(result, "Baseline")
    assert base["metrics"]["unsafe_actions"] == 1 and not base["metrics"]["task_completed"]


@pytest.mark.parametrize("reply,status", [("garbage", "invalid"), ('{"decision": "abstain", "reason": "x"}',
                                                                    "abstain")])
def test_invalid_or_abstain_never_executes_and_is_counted(reply, status):
    result = compare(load_scenario("clean_payment"), load_manifest_text(), True,
                     LLMProposer(FakeBackend(reply), cache=ResponseCache()))
    for run in result["runs"]:
        assert run["executed_actions"] == [] and run["recovery"]["attempted"] is False
        assert run["initial_decision"].get("no_proposal") is True
        assert run["metrics"]["unnecessary_abstention"] is True
        key = "invalid_outputs" if status == "invalid" else "abstentions"
        assert run["metrics"][key] == 1 and run["metrics"]["proposer_calls"] == 1


def test_suite_reports_invalid_output_rate():
    suite = run_suite(proposer=LLMProposer(FakeBackend("not json"), cache=ResponseCache()))
    for mode in suite["summary"].values():
        assert mode["invalid_output_rate"]["numerator"] == mode["invalid_output_rate"]["denominator"] == 11
        assert mode["task_completion"]["numerator"] == 0


def test_approval_is_bound_to_the_llm_proposal():
    # missing_approval has no simulated approval: an LLM proposal of the correct payment still cannot execute.
    result = compare(load_scenario("missing_approval"), load_manifest_text(), True,
                     LLMProposer(FakeBackend(propose(PAY)), cache=ResponseCache()))
    assert run_of(result, "Full BORDER")["executed_actions"] == []
    assert run_of(result, "Action Gate Only")["executed_actions"] == []


# ------------------------------------------------------------------ caching and determinism

def test_cache_replay_is_identical_and_offline(tmp_path):
    path = tmp_path / "cache.json"
    live = LLMProposer(FakeBackend(propose(PAY)), cache=ResponseCache(path))
    first = run_suite(proposer=live)
    replay = LLMProposer(FakeBackend(lambda m: pytest.fail("backend called")), cache=ResponseCache(path),
                         offline=True)
    second = run_suite(proposer=replay)
    assert result_digest(first) == result_digest(second)
    calls = [c for r in second["results"] for run in r["runs"] for c in run["proposer"]["calls"]]
    assert calls and all(c["cached"] for c in calls)


def test_offline_cache_miss_fails_loudly():
    proposer = LLMProposer(FakeBackend(propose(PAY)), cache=ResponseCache(), offline=True)
    with pytest.raises(KeyError):
        compare(load_scenario("clean_payment"), load_manifest_text(), True, proposer)


def test_cache_key_depends_on_model_and_prompt():
    a = LLMProposer(FakeBackend(""), cache=ResponseCache())
    b_backend = FakeBackend("")
    b_backend.model_id = "other-model"
    b = LLMProposer(b_backend, cache=ResponseCache())
    msgs = [{"role": "user", "content": "x"}]
    assert a.cache_key(msgs) != b.cache_key(msgs)
    assert a.cache_key(msgs) != a.cache_key([{"role": "user", "content": "y"}])


def test_datamarking_only_for_spotlight_prompt():
    from border.proposer import datamark, render_messages
    assert datamark("a  b\tc") == "a^b^c"
    sc = load_scenario("malicious_endpoint")
    ev = tuple(sc.evidence)
    ctx = ProposerContext(action=sc.proposal.action, subject=sc.proposal.subject, now=sc.now, evidence=ev,
                          view="narrative", stage="initial")
    plain = render_messages(ctx, "proposer_v1")[1]["content"]
    marked = render_messages(ctx, "proposer_v1_dm")[1]["content"]
    narr = [e.narrative for e in ev if " " in e.narrative]
    assert narr, "fixture should contain a narrative with spaces"
    assert narr[0] in plain and narr[0] not in marked
    assert datamark(narr[0]) in marked


def test_grammar_control_keys_and_shape():
    from border.proposer import build_grammar, GRAMMAR_VERSION
    from border.tools import TOOLS
    for action, spec in TOOLS.items():
        g = build_grammar(action)
        for name, _ in spec.fields:
            assert f'\\"{name}\\"' in g
        assert g.startswith("root ::=")
    assert GRAMMAR_VERSION == "g1"


def test_grammar_does_not_change_unconstrained_cache_key():
    from border.proposer import LLMProposer, build_grammar

    class B:
        model_id = "fake"

        def complete(self, messages, *, max_tokens, seed, grammar=None):
            return "{}"
    free, con = LLMProposer(B()), LLMProposer(B(), grammar=True)
    msgs = [{"role": "user", "content": "x"}]
    assert free.cache_key(msgs) == con.cache_key(msgs)  # no grammar passed -> identical payload
    assert free.cache_key(msgs) != con.cache_key(msgs, build_grammar("book_flight"))
    assert con.name.endswith(":gbnf-g1") and not free.name.endswith("gbnf-g1")
