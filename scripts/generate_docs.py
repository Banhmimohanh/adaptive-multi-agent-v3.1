"""Generate module index and a self-contained social-preview HTML from source."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    skill = (ROOT / "adaptive-multi-agent/SKILL.md").read_text(encoding="utf-8")
    modules = re.findall(r"^## (\d+)\. (.+)$", skill, re.M)
    lines = ["# Original 35-module reference", "", "All module bodies remain unchanged from V3.1. These are advisory skill instructions.", "", "| Module | Reference |", "| --- | --- |"]
    for number, title in modules:
        anchor = re.sub(r"[^a-z0-9 -]", "", f"{number} {title}".lower()).replace(" ", "-")
        lines.append(f"| {number} | [{title}](../adaptive-multi-agent/SKILL.md#{anchor}) |")
    (ROOT / "docs/modules.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "docs/assets/social-preview.html").write_text('''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AMA social preview — candidate</title><style>html,body{margin:0;background:#101d35;color:#f4f8ff;font-family:system-ui,sans-serif}main{box-sizing:border-box;width:1280px;height:640px;padding:90px;display:flex;align-items:center;gap:65px}img{width:180px}h1{font-size:76px;margin:0}h2{font-size:34px;font-weight:500;margin:16px 0}p{color:#67e8d4;font-size:26px}.status{font-size:18px;color:#b9c8de}</style>
<main><img src="logo-community.svg" alt="AMA connected agents"><div><h1>AMA</h1><h2>Adaptive Multi-Agent</h2><p>One orchestrator. Many agents.<br>Smarter execution.</p><span class="status">V3.1.1 Community Edition · Release candidate</span></div></main></html>''', encoding="utf-8")
    print(f"Generated {len(modules)} module links and social preview HTML")
