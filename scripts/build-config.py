"""
Write mkdocs.build.yml, which is mkdocs.yml plus the llmstxt plugin.

The llmstxt sections are derived from the navigation in user-documentation, so
llms.txt always lists the same pages as the site menu. Pages that are published
but not in the navigation (moved or outdated ones) are left out on purpose. The
introduction at the top of llms.txt is ospool-llms.md, next to the navigation.
"""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NAV_CONFIG = ROOT / "user-documentation/data/configs/ospool.yml"
LLMS_INTRO = ROOT / "user-documentation/data/configs/ospool-llms.md"
OUTPUT = ROOT / "mkdocs.build.yml"


def pages(items):
    """Yield every local Markdown page in a navigation subtree"""
    for item in items:
        value = next(iter(item.values())) if isinstance(item, dict) else item
        if isinstance(value, list):
            yield from pages(value)
        elif value.endswith(".md") and "://" not in value:
            yield value


def sections(nav):
    """Map each second level navigation heading to its pages"""
    result = {}
    for top in nav:
        _, groups = next(iter(top.items()))
        if not isinstance(groups, list):
            continue  # The home page has no documentation of its own
        for group in groups:
            title, children = next(iter(group.items()))
            children = children if isinstance(children, list) else [children]
            result.setdefault(title.strip(), []).extend(pages(children))
    return {title: found for title, found in result.items() if found}


def main():
    nav = yaml.safe_load(NAV_CONFIG.read_text())["nav"]
    config = {
        "INHERIT": "./mkdocs.yml",
        "plugins": [
            "search",
            {
                "llmstxt": {
                    "markdown_description": LLMS_INTRO.read_text(),
                    "full_output": "llms-full.txt",
                    "sections": sections(nav),
                }
            },
        ],
    }
    OUTPUT.write_text(yaml.safe_dump(config, sort_keys=False, width=1000))


if __name__ == "__main__":
    main()
