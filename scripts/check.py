"""Check that links work and that every review and policy shown in the guides is real.

Usage: python3 scripts/check.py ENGINE [--write]
ENGINE is a checkout of AndesOps/andesops at the version that the guides describe.
"""

import contextlib
import io
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
REVIEW = re.compile(r"<!-- review: (\S+) ?(.*?) -->\n```text\n(.*?)```\n", re.S)


def anchors(text):
    return {re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
            for title in re.findall(r"^#+ (.+)$", text, re.M)}


def links(page, text):
    for pair in re.findall(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"", text):
        link = pair[0] or pair[1]
        name, _, anchor = link.partition("#")
        if "://" in link:
            continue
        target = (page.parent / name).resolve() if name else page
        if not target.exists():
            yield f"{page.name}: {link} does not exist"
        elif anchor and anchor not in anchors(target.read_text(encoding="utf-8")):
            yield f"{page.name}: {link} has no such section"


def main(engine, write):
    sys.path.insert(0, str(engine / "src"))
    from andesops.cli import main as andesops
    from andesops.policy import PolicyError, parse_policy

    version = tomllib.loads((engine / "pyproject.toml").read_text())["project"]["version"]
    problems, reviews, policies = [], 0, 0
    for page in PAGES:
        text = page.read_text(encoding="utf-8")

        def real(match):
            plan = engine / "tests" / "fixtures" / "azurerm" / match[1]
            with contextlib.redirect_stdout(io.StringIO()) as out:
                andesops(["scan", f"--plan={plan}", "--format=text", *match[2].split()])
            return f"<!-- review: {match[1]} {match[2]} -->\n```text\n{out.getvalue()}```\n"

        updated = REVIEW.sub(real, text)
        reviews += len(REVIEW.findall(text))
        if updated != text:
            if write:
                page.write_text(updated, encoding="utf-8")
            else:
                problems.append(f"{page.name}: a review is not what AndesOps prints")
        for block in re.findall(r"```toml\n(.*?)```", text, re.S):
            policies += 1
            try:
                parse_policy(tomllib.loads(block))
            except (PolicyError, tomllib.TOMLDecodeError) as error:
                problems.append(f"{page.name}: invalid policy: {error}")
        for found in re.findall(r"andesops-(\d\S+?)-py3", text):
            if found != version:
                problems.append(f"{page.name}: describes {found} instead of {version}")
        problems += links(page, text)
    print(f"{len(PAGES)} pages, {reviews} reviews and {policies} policies checked.")
    print("\n".join(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]).resolve(), "--write" in sys.argv[2:]))
