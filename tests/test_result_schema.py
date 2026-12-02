from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator


@pytest.mark.parametrize(
    "tool",
    ["qwen_image", "qwen_image_task_retrieve", "qwen_image_tasks_retrieve_batch"],
)
@pytest.mark.parametrize(
    "value",
    [
        {},  # A task may still be pending.
        {"status": "pending", "task_id": "task"},
        {"status": "succeeded", "data": [{"image_url": "https://example.invalid/image.png"}]},
        {"items": [{"status": "pending", "result": {}}, {"status": "succeeded"}]},
        {"trace_id": None, "data": {"nested": [None, 42, False, {"extra": "value"}]}},
        {"name": "a file-like key", "url": "https://example.invalid/file"},
        None,
        [],
        "not an object",
        42,
    ],
)
def test_result_schema_preserves_arbitrary_object_contract(tool, value):
    definition = yaml.safe_load(Path(f"tools/{tool}.yaml").read_text())
    result_schema = definition["output_schema"]["properties"]["result"]
    Draft202012Validator.check_schema(result_schema)
    previous_schema = {"type": "object"}
    assert Draft202012Validator(result_schema).is_valid(value) == Draft202012Validator(
        previous_schema
    ).is_valid(value)
