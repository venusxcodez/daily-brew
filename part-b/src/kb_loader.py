import json
from pathlib import Path

REQUIRED_FIELDS = ("id", "topic", "text")
DEFAULT_KB_DIR = Path(__file__).resolve().parent.parent / "kb"


def load_knowledge_base(kb_dir=None):
    """Load and validate all JSON knowledge-base entries from the kb directory."""
    kb_path = Path(kb_dir) if kb_dir is not None else DEFAULT_KB_DIR

    if not kb_path.exists() or not kb_path.is_dir():
        raise FileNotFoundError(f"Knowledge-base directory not found: {kb_path}")

    json_files = sorted(kb_path.glob("*.json"))
    entries = []

    for file_path in json_files:
        try:
            raw_text = file_path.read_text(encoding="utf-8")
            entry = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"Invalid JSON in '{file_path.name}' at line {exc.lineno}, column {exc.colno}: {exc.msg}"
            ) from exc

        if not isinstance(entry, dict):
            raise ValueError(
                f"Invalid format in '{file_path.name}': expected a JSON object, got {type(entry).__name__}."
            )

        missing_fields = [field for field in REQUIRED_FIELDS if field not in entry]
        if missing_fields:
            missing_list = ", ".join(missing_fields)
            raise ValueError(
                f"Missing required field(s) in '{file_path.name}': {missing_list}."
            )

        empty_fields = [
            field
            for field in REQUIRED_FIELDS
            if not isinstance(entry[field], str) or not entry[field].strip()
        ]
        if empty_fields:
            empty_list = ", ".join(empty_fields)
            raise ValueError(
                f"Field(s) must be non-empty strings in '{file_path.name}': {empty_list}."
            )

        entries.append(entry)

    return entries


if __name__ == "__main__":
    kb_entries = load_knowledge_base()
    print(f"Loaded {len(kb_entries)} knowledge-base entries.")
    for item in kb_entries:
        print(f"- {item['id']} ({item['topic']}): {item['text'][:60]}...")
