import pytest
import yaml
from border.manifest import parse_manifest
from border.simulator import load_manifest_text, load_scenario
from border.state import Episode


@pytest.fixture
def manifest():
    return parse_manifest(load_manifest_text())


@pytest.fixture
def clean():
    return load_scenario('clean_flight')


@pytest.fixture
def episode(manifest, clean):
    ep = Episode(manifest)
    ep.observe(clean.evidence)
    return ep


def yaml_text(data):
    class Dumper(yaml.SafeDumper):
        def ignore_aliases(self, value):
            return True
    return yaml.dump(data, Dumper=Dumper, sort_keys=False)
