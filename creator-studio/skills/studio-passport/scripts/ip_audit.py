#!/usr/bin/env python3
"""Verify that ~/.creator-passport contains zero employer/channel proprietary terms or paths."""
import argparse
import json
import re
import sys
from pathlib import Path

TEXT_EXTS = {".md", ".json", ".html", ".css", ".js", ".ts", ".py"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--passport", default="~/.creator-passport")
    parser.add_argument("--workspace", help="Optional active company workspace to check brand terms against")
    args = parser.parse_args()

    passport = Path(args.passport).expanduser().resolve()
    forbidden_terms = []

    if args.workspace:
        cfg = Path(args.workspace).expanduser().resolve() / "channel-config.json"
        if cfg.exists():
            data = json.loads(cfg.read_text(encoding="utf-8"))
            for key in ("channel_name", "company_name", "brand_name"):
                val = data.get(key, "")
                if isinstance(val, str) and len(val.strip()) >= 3:
                    forbidden_terms.append(val.strip())
            for url in data.get("social_links", []):
                if isinstance(url, str) and len(url) > 5:
                    forbidden_terms.append(url.strip())

    findings = []
    for f in passport.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in TEXT_EXTS:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        for idx, line in enumerate(text.splitlines(), start=1):
            for term in forbidden_terms:
                if re.search(re.escape(term), line, re.IGNORECASE):
                    findings.append({
                        "file": str(f.relative_to(passport)),
                        "line": idx,
                        "reason": f"Matches company/channel term '{term}'",
                        "snippet": line.strip()[:120],
                    })
            if "/video-studio/" in line or "brand-kit/" in line:
                findings.append({
                    "file": str(f.relative_to(passport)),
                    "line": idx,
                    "reason": "References external channel workspace path",
                    "snippet": line.strip()[:120],
                })

    result = {"clean": len(findings) == 0, "checked_terms": forbidden_terms, "findings": findings}
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["clean"] else 1)


if __name__ == "__main__":
    main()
