import json
import re
from pathlib import Path

SRC = Path("data/appsec_knowledge.json")
OUT = Path("data/raw")


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    records = json.loads(SRC.read_text(encoding="utf-8"))
    for rec in records:
        filename = f"{rec['id']}-{slugify(rec['title'])}.md"
        front_matter = "\n".join([
            "---",
            f"id: {rec['id']}",
            f"title: {rec['title']}",
            f"owasp_category: {rec['owasp_category']}",
            f"cwe: {rec['cwe']}",
            f"severity: {rec['severity']}",
            f"source: {rec['source']}",
            f"tags: {', '.join(rec['tags'])}",
            "---",
            "",
        ])
        body = f"# {rec['title']}\n\n{rec['text']}\n"
        (OUT / filename).write_text(front_matter + body, encoding="utf-8")
        print("written:", filename)


if __name__ == "__main__":
    main()
