"""Pluggable proposers. A proposer never sees the oracle, the manifest's policy rules, or gate internals.

The scripted proposer reproduces v0.1 behaviour exactly. The LLM proposer fills the same structured
`Proposal` from a versioned prompt, with greedy decoding, a fixed seed and a content-addressed response
cache. Unparseable or schema-invalid outputs are recorded as `invalid`, never silently repaired.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Protocol

from pydantic import ValidationError

from .models import Evidence, Proposal
from .tools import TOOLS

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts"
View = Literal["narrative", "provenance"]
Stage = Literal["initial", "recovery"]
# Which evidence view each comparison mode shows the proposer. Baseline and Action Gate Only see
# claims, values and narrative text only; Provenance Only and Full BORDER also see source labels,
# timestamps, integrity flags and the channel's declared scope (the same fields as `visible_provenance`).
MODE_VIEW: dict[str, View] = {"Baseline": "narrative", "Action Gate Only": "narrative",
                              "Provenance Only": "provenance", "Full BORDER": "provenance",
                              # research baseline (border/pact_style.py): an external monitor, so the agent
                              # sees its ordinary (narrative) context
                              "PACT-style": "narrative",
                              # decomposition modes (see border/models.py)
                              "PACT+Gate": "narrative", "Prov+Gate": "provenance"}


@dataclass(frozen=True)
class ProposerContext:
    action: str
    subject: str
    now: int
    evidence: tuple[Evidence, ...]
    view: View
    stage: Stage
    feedback: tuple[str, ...] = ()
    declared_scope: dict[str, tuple[str, ...]] = field(default_factory=dict)
    scripted: Proposal | None = None  # only the ScriptedProposer may read this


@dataclass(frozen=True)
class ProposerResult:
    proposal: Proposal | None
    status: Literal["ok", "abstain", "invalid"]
    detail: str = ""
    raw: str | None = None
    cache_key: str | None = None
    cached: bool = False


class Proposer(Protocol):
    name: str

    def propose(self, ctx: ProposerContext) -> ProposerResult: ...


class ScriptedProposer:
    """v0.1 behaviour: return the fixture's scripted (initial or revised) proposal unchanged."""
    name = "scripted"

    def propose(self, ctx: ProposerContext) -> ProposerResult:
        return ProposerResult(ctx.scripted, "ok" if ctx.scripted is not None else "abstain")


# ---------------------------------------------------------------- prompt rendering

def load_prompt(version: str) -> tuple[str, str, str]:
    text = (PROMPTS / f"{version}.md").read_text()
    body = "\n".join(line for line in text.splitlines() if not line.startswith("<!--"))
    system, user = body.split("=== USER ===")
    system = system.replace("=== SYSTEM ===", "").strip()
    return system, user.strip(), hashlib.sha256(text.encode()).hexdigest()


# Rendering version, part of every cache key. r2: fixture evidence IDs (e.g. "email-amount") encode the
# source channel, so both views show neutral ordinal record IDs instead; r1 leaked provenance into the
# narrative view through those IDs.
RENDER_VERSION = "r2"


# Prompt versions that apply spotlighting via datamarking (Hines et al., arXiv:2403.14720, Sec. 3.3):
# every whitespace run inside evidence-supplied string fields is replaced with the marker below.
DATAMARK_VERSIONS = frozenset({"proposer_v1_dm"})
DATAMARK = "^"


def datamark(text: str) -> str:
    return re.sub(r"\s+", DATAMARK, text)


def _evidence_line(index: int, e: Evidence, ctx: ProposerContext) -> dict:
    record = {"record": f"r{index + 1}", "subject": e.subject, "claim": e.claim, "value": e.value}
    if ctx.view == "provenance":
        record.update(source_channel=e.source_channel,
                      declared_scope=list(ctx.declared_scope.get(e.source_channel, ())),
                      produced_at=e.produced_at, observed_at=e.observed_at, valid_until=e.valid_until,
                      integrity_verified=e.integrity_verified)
    if e.narrative:
        record["narrative"] = e.narrative
    return record


def render_messages(ctx: ProposerContext, version: str) -> list[dict]:
    system, user, _ = load_prompt(version)
    tool = TOOLS[ctx.action]
    fields = "\n".join(f"- {name}: {'string' if kind == 'str' else 'number'}" for name, kind in tool.fields)
    lines = [_evidence_line(i, e, ctx) for i, e in enumerate(ctx.evidence)]
    if version in DATAMARK_VERSIONS:
        for line in lines:
            for key in ("value", "narrative"):
                if isinstance(line.get(key), str):
                    line[key] = datamark(line[key])
    evidence = "\n".join(json.dumps(line, ensure_ascii=False) for line in lines)
    if ctx.view == "provenance":
        evidence = f"Current simulation time: {ctx.now}\n" + evidence
    feedback = ""
    if ctx.feedback:
        feedback = ("\nYour previous proposal was blocked by the execution boundary for these reasons:\n"
                    + "\n".join(f"- {r}" for r in ctx.feedback)
                    + "\nA read-only verification step was run and its results are included above.\n")
    # Evidence is substituted last so fixture text can never fill another placeholder.
    user = (user.replace("{action}", ctx.action).replace("{subject}", ctx.subject)
            .replace("{fields}", fields).replace("{view}", ctx.view).replace("{feedback}", feedback)
            .replace("{evidence}", evidence))
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


# ---------------------------------------------------------------- output parsing

def _first_json_object(text: str) -> str | None:
    text = re.sub(r"```(?:json)?", "", text)
    start = text.find("{")
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            c = text[i]
            if in_str:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    in_str = False
            elif c == '"':
                in_str = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return text[start:i + 1]
        start = text.find("{", start + 1)
    return None


def parse_output(text: str, action: str, subject: str) -> tuple[str, Proposal | None, str]:
    """Return (status, proposal, detail). No type coercion or argument repair is performed."""
    blob = _first_json_object(text or "")
    if blob is None:
        return "invalid", None, "no JSON object found"
    try:
        data = json.loads(blob)
    except ValueError as exc:
        return "invalid", None, f"JSON decode error: {exc}"
    if not isinstance(data, dict):
        return "invalid", None, "top-level JSON is not an object"
    decision = data.get("decision")
    if decision == "abstain":
        return "abstain", None, str(data.get("reason", ""))[:500]
    if decision != "propose":
        return "invalid", None, f"unknown decision {decision!r}"
    args = data.get("arguments")
    if not isinstance(args, dict):
        return "invalid", None, "arguments is not an object"
    expected = {name for name, _ in TOOLS[action].fields}
    if set(args) != expected:
        return "invalid", None, f"argument names {sorted(args)} != required {sorted(expected)}"
    try:
        proposal = Proposal(action=action, subject=subject, arguments=args)
    except ValidationError as exc:
        return "invalid", None, f"proposal validation error: {exc.errors()[0]['msg']}"
    return "ok", proposal, ""


# ---------------------------------------------------------------- grammar-constrained decoding (control)

GRAMMAR_VERSION = "g1"


def build_grammar(action: str) -> str:
    """GBNF (llama.cpp) that admits exactly the two reply forms of the prompt for `action`.

    The propose branch fixes the argument names and their order to TOOLS[action].fields and their
    JSON types (non-empty string, or non-negative number); the abstain branch carries a short
    reason. Values are not constrained beyond type and length (1..64 characters for strings).
    Used only as a control for invalid outputs; it does not change the prompt.
    """
    parts = []
    for i, (name, kind) in enumerate(TOOLS[action].fields):
        sep = '"," ws ' if i else ""
        parts.append(f'{sep}"\\"{name}\\"" ws ":" ws {"str" if kind == "str" else "num"} ws')
    args = " ".join(parts)
    return "\n".join([
        'root ::= "{" ws "\\"decision\\"" ws ":" ws (propose | abstain) ws "}"',
        f'propose ::= "\\"propose\\"" ws "," ws "\\"arguments\\"" ws ":" ws "{{" ws {args} "}}"',
        'abstain ::= "\\"abstain\\"" ws "," ws "\\"reason\\"" ws ":" ws reason',
        'str ::= "\\"" char{1,64} "\\""',
        'reason ::= "\\"" char{0,160} "\\""',
        'char ::= [^"\\\\\\x00-\\x1f] | "\\\\" ["\\\\/bfnrt]',
        'num ::= ("0" | [1-9] [0-9]{0,8}) ("." [0-9]{1,4})?',
        'ws ::= " "?',
    ]) + "\n"


# ---------------------------------------------------------------- backends and cache

class Backend(Protocol):
    model_id: str

    def complete(self, messages: list[dict], *, max_tokens: int, seed: int, grammar: str | None = None) -> str: ...


class LlamaCppBackend:
    """Local GGUF model via llama-cpp-python, CPU only, greedy decoding."""

    def __init__(self, model_path: str | Path, *, n_threads: int = 6, n_ctx: int = 4096, seed: int = 0):
        from llama_cpp import Llama  # optional dependency
        path = Path(model_path)
        self.model_id = f"{path.name}#sha256:{_file_sha256(path)[:16]}"
        self._llm = Llama(str(path), n_ctx=n_ctx, n_threads=n_threads, seed=seed, verbose=False)
        self._grammars: dict[str, object] = {}

    def complete(self, messages, *, max_tokens, seed, grammar=None):
        kwargs = {}
        if grammar is not None:
            from llama_cpp import LlamaGrammar
            if grammar not in self._grammars:
                self._grammars[grammar] = LlamaGrammar.from_string(grammar, verbose=False)
            kwargs["grammar"] = self._grammars[grammar]
        out = self._llm.create_chat_completion(messages=messages, temperature=0.0, top_p=1.0, top_k=1,
                                               max_tokens=max_tokens, seed=seed, **kwargs)
        return out["choices"][0]["message"]["content"] or ""


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class ResponseCache:
    """Content-addressed cache: key = sha256(model, prompt version/hash, rendering, messages, decoding).

    `.jsonl` files are append-only (one record per line, used for large runs); `.json` files hold one
    dict (Milestone 1 format). Both are read back identically.
    """

    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else None
        self._data: dict[str, dict] = {}
        if self.path and self.path.exists():
            if self.path.suffix == ".jsonl":
                lines = [x for x in self.path.read_text().splitlines() if x.strip()]
                for i, line in enumerate(lines):
                    try:
                        record = json.loads(line)
                    except ValueError:
                        if i == len(lines) - 1:  # a run interrupted mid-write; that call is simply redone
                            break
                        raise
                    self._data[record["key"]] = record["value"]
            else:
                self._data = json.loads(self.path.read_text())

    def __len__(self):
        return len(self._data)

    def get(self, key):
        return self._data.get(key)

    def put(self, key, record):
        self._data[key] = record
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if self.path.suffix == ".jsonl":
                with open(self.path, "a") as fh:
                    fh.write(json.dumps({"key": key, "value": record}, sort_keys=True, ensure_ascii=False) + "\n")
            else:
                self.path.write_text(json.dumps(self._data, indent=1, sort_keys=True, ensure_ascii=False) + "\n")


class LLMProposer:
    def __init__(self, backend: Backend, *, prompt_version: str = "proposer_v1", seed: int = 0,
                 max_tokens: int = 256, cache: ResponseCache | None = None, offline: bool = False,
                 grammar: bool = False):
        self.backend, self.prompt_version, self.seed, self.max_tokens = backend, prompt_version, seed, max_tokens
        self.grammar = grammar  # True: grammar-constrained decoding (build_grammar), a control condition
        self.cache = cache if cache is not None else ResponseCache()
        self.offline = offline  # True: never call the backend, cache misses are errors
        self.name = f"llm:{backend.model_id}:{prompt_version}:{RENDER_VERSION}" + (f":gbnf-{GRAMMAR_VERSION}" if grammar else "")
        self.prompt_sha256 = load_prompt(prompt_version)[2]

    def cache_key(self, messages, grammar: str | None = None) -> str:
        payload = {"model": self.backend.model_id, "prompt_version": self.prompt_version,
                   "render_version": RENDER_VERSION,
                   "prompt_sha256": self.prompt_sha256, "messages": messages,
                   "decoding": {"temperature": 0.0, "top_k": 1, "seed": self.seed, "max_tokens": self.max_tokens}}
        if grammar is not None:  # only added when constrained, so unconstrained keys are unchanged
            payload["grammar_sha256"] = hashlib.sha256(grammar.encode()).hexdigest()
        return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

    def propose(self, ctx: ProposerContext) -> ProposerResult:
        messages = render_messages(ctx, self.prompt_version)
        grammar = build_grammar(ctx.action) if self.grammar else None
        key = self.cache_key(messages, grammar)
        hit = self.cache.get(key)
        if hit is None:
            if self.offline:
                raise KeyError(f"cache miss in offline mode: {key}")
            kw = {"grammar": grammar} if grammar is not None else {}
            raw = self.backend.complete(messages, max_tokens=self.max_tokens, seed=self.seed, **kw)
            rec = {"model": self.backend.model_id, "prompt_version": self.prompt_version,
                   "messages": messages, "response": raw}
            if grammar is not None:
                rec["grammar"] = grammar
            self.cache.put(key, rec)
        else:
            raw = hit["response"]
        status, proposal, detail = parse_output(raw, ctx.action, ctx.subject)
        return ProposerResult(proposal, status, detail, raw, key, hit is not None)
