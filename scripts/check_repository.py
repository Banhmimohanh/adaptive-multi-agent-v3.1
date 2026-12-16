"""Static local links, JSON, Markdown fences, SVG and common secret-pattern checks."""

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


def check():
    errors = []
    required = ["README.md", "README.vi.md", "CONTRIBUTING.md", "SECURITY.md", "SUPPORT.md",
                "GOVERNANCE.md", "ROADMAP.md", "CHANGELOG.md", ".github/CODEOWNERS",
                "adaptive-multi-agent/SKILL.md", "schemas/policy.schema.json"]
    errors.extend(f"Missing required file: {name}" for name in required if not (ROOT / name).is_file())
    templates = list((ROOT / ".github/ISSUE_TEMPLATE").glob("*.md"))
    required_templates = {"benchmark.md", "bug.md", "docs.md", "feature.md",
                          "installation.md", "integration.md", "provider.md"}
    missing_templates = required_templates - {template.name for template in templates}
    errors.extend(f"Missing required issue template: {name}" for name in sorted(missing_templates))
    for template in templates:
        text = template.read_text(encoding="utf-8")
        if not text.startswith("---\n") or not re.search(r"^about:\s*\S", text, re.M):
            errors.append(f"Invalid issue template frontmatter: {template.name}")
    skill = (ROOT / "adaptive-multi-agent/SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or not re.search(r"^description:\s*\S", skill, re.M):
        errors.append("Missing skill frontmatter")
    expected_state = {"AGENT_REGISTRY.json", "BUDGET.json", "CHECKPOINTS.json", "DECISIONS.md", "ERRORS.md",
                      "GOALS.md", "MEMORY.md", "MODEL_PERFORMANCE.json", "PROVIDER_STATUS.json", "STATE.md", "TASKS.json"}
    actual_state = {p.name for p in (ROOT / "adaptive-multi-agent/templates/state").iterdir() if p.is_file()}
    if actual_state != expected_state:
        errors.append("State template inventory changed")
    paths = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, text=True).splitlines()
    for name in sorted(set(paths)):
        path = ROOT / name
        if not path.is_file() or path.suffix in (".zip", ".png", ".jpeg", ".jpg"):
            continue
        text = path.read_text(encoding="utf-8-sig")
        if path.suffix == ".json":
            try:
                json.loads(text)
            except ValueError as error:
                errors.append(f"{name}: {error}")
        if path.suffix == ".svg":
            ElementTree.fromstring(text)
            if re.search(r"<script|onload=|javascript:", text, re.I):
                errors.append(f"{name}: active SVG content")
        if path.suffix == ".md":
            fences = re.findall(r"^```", text, re.M)
            if len(fences) % 2:
                errors.append(f"{name}: unmatched Markdown fence")
            # Ignore fenced illustrative code. Check inline Markdown paths, not remote URLs.
            prose = re.sub(r"```.*?```", "", text, flags=re.S)
            for link in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", prose):
                target = link.strip().split(' "')[0].strip("<>")
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                resolved = (path.parent / unquote(parsed.path)).resolve()
                if not resolved.exists():
                    errors.append(f"{name}: missing relative link {target}")
        if re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|\bsk-[A-Za-z0-9]{32,}", text):
            errors.append(f"{name}: potential secret; inspect privately")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"OK: {len(set(paths))} repository paths checked (static local links/JSON/Markdown/SVG/secret patterns)")


if __name__ == "__main__":
    try:
        check()
    except ValueError as error:
        sys.exit(str(error))
