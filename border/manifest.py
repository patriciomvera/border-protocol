"""YAML policy parsing. A new policy starts a new episode; unknown fields fail closed."""
import hashlib
import json

import yaml

from .models import Manifest

MAX_DOCUMENT_BYTES = 100_000


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def _mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise ValueError("YAML mapping keys must be strings")
        if key in result:
            raise ValueError(f"Duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def canonical(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def parse_manifest(text: str) -> Manifest:
    if len(text.encode()) > MAX_DOCUMENT_BYTES:
        raise ValueError("Manifest exceeds the 100 KB simulator limit")
    # Aliases are unnecessary in this tiny contract and invite expansion/cycles.
    depth = 0
    for event in yaml.parse(text):
        if isinstance(event, yaml.AliasEvent):
            raise ValueError("YAML aliases are not supported")
        if isinstance(event, (yaml.MappingStartEvent, yaml.SequenceStartEvent)):
            depth += 1
            if depth > 32:
                raise ValueError("Manifest nesting exceeds the simulator limit")
        elif isinstance(event, (yaml.MappingEndEvent, yaml.SequenceEndEvent)):
            depth -= 1
    return Manifest.model_validate(yaml.load(text, Loader=UniqueKeyLoader))
