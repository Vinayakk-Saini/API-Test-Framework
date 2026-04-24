# utils/validators.py

import json
from pathlib import Path
from jsonschema import validate


def validate_json_schema(data, schema_file):
    """Validate data against a JSON schema file."""
    schema_path = Path(__file__).parent.parent / "schema" / schema_file
    with open(schema_path) as f:
        schema = json.load(f)
    validate(instance=data, schema=schema)
    