#!/usr/bin/env python3
"""Validate the Uni-1 series without overwriting editorial translations.

The former two-template generator produced identical articles. Keep this
entry point read-only for callers that still run it before building.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "src" / "content" / "blog"
LOCALES = "en zh-cn zh-tw es ar pt id ms fr ru hi ja de ko tr vi th it fa nl pl sv uk ro".split()
FILES = [
    "uni1-ai-image-generation-creative-freedom.md",
    "luma-uni1-paradigm-revolution.md",
    "luma-uni1-vs-nano-banana-case-review.md",
    "uni1-aesthetic-rising-star-prompt-test.md",
    "uni1-vs-nanobanana-chinese-team-breakthrough.md",

    "uni1-transformer-reshapes-image-generation.md",
    "dark-horse-image-model-praised-by-nano-banana-lead.md",
    "uni1-real-challenger-to-nano-banana-dominance.md",
    "uni1-autoregressive-architecture-image-generation.md",
    "new-model-that-can-rival-nanobanana.md",
]


def check():
    bodies = {}
    for locale in LOCALES:
        for name in FILES:
            path = ROOT / locale / name
            _, metadata, body = path.read_text(encoding="utf-8").split("---\n", 2)
            if f'lang: "{locale}"' not in metadata.splitlines():
                raise ValueError(f"{path}: incorrect language")
            links = re.findall(r"\]\((/[^)]+)\)", body)
            if not links or any(not link.startswith(f"/{locale}/") for link in links):
                raise ValueError(f"{path}: missing or mismatched local article link")
            # Changing headings and destinations alone must not pass as a rewrite.
            copy = re.sub(r"^#+ .*?$", "", body, flags=re.MULTILINE)
            copy = re.sub(r"\]\([^)]+\)", "]", copy)
            key = " ".join(copy.casefold().split())
            if not key or key in bodies:
                raise ValueError(f"{path}: empty or repeated copy ({bodies.get(key)})")
            bodies[key] = path
    print(f"Checked {len(bodies)} Uni-1 articles across {len(LOCALES)} languages")


if __name__ == "__main__":
    check()
