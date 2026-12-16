"""Resolve repository-only Markdown links in the optional standalone MkDocs site."""

import re
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SOURCE = "https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/blob/community/v3.1.1/"


def on_page_markdown(markdown, page, **kwargs):
    parent = DOCS / Path(page.file.src_uri).parent

    def replace(match):
        label, target = match.groups()
        parsed = urlsplit(target)
        if parsed.scheme or not parsed.path:
            return match.group(0)
        path = (parent / parsed.path).resolve()
        if path.is_relative_to(ROOT) and not path.is_relative_to(DOCS):
            url = SOURCE + quote(path.relative_to(ROOT).as_posix())
            if parsed.fragment:
                url += "#" + parsed.fragment
            return f"[{label}]({url})"
        return match.group(0)

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", replace, markdown)
