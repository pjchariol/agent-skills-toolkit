"""Validate the skills, README pairs, and synthetic evaluation tests."""

import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from skills_ref import validate


ROOT = Path(__file__).resolve().parents[1]


def local_links(markdown, text):
    for block in markdown.parse(text):
        for token in block.children or ():
            if token.type == "link_open":
                href = token.attrGet("href")
            elif token.type == "image":
                href = token.attrGet("src")
            else:
                continue
            url = urlsplit(href)
            if url.path and not (url.scheme or url.netloc or url.path.startswith("/")):
                yield Path(unquote(url.path))


def check_markdown():
    output = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "*.md"],
        cwd=ROOT,
    )
    paths = {Path(os.fsdecode(name)) for name in output.split(b"\0") if name}
    markdown = MarkdownIt("commonmark")
    errors = []
    links_by_path = {}

    for path in sorted(paths):
        source = ROOT / path
        if not source.resolve().is_relative_to(ROOT):
            errors.append(f"{path}: Markdown source points outside the repository")
            continue
        if not source.is_file():
            continue
        links = set(local_links(markdown, source.read_text(encoding="utf-8")))
        links_by_path[path] = links
        for target in sorted(links):
            destination = (source.parent / target).resolve()
            if not destination.is_relative_to(ROOT):
                errors.append(f"{path}: relative link points outside the repository: {target}")
            elif not destination.exists():
                errors.append(f"{path}: broken relative link: {target}")

    counterparts = {"README.md": "README.fr.md", "README.fr.md": "README.md"}
    for path, links in links_by_path.items():
        if path.name in counterparts:
            counterpart = Path(counterparts[path.name])
            if counterpart not in links:
                errors.append(f"{path}: missing language link to {counterpart}")

    print(f"Checked relative links and README pairs in {len(links_by_path)} Markdown files.", flush=True)
    return errors


def main():
    skills = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    errors = [
        f"{skill.relative_to(ROOT)}: {problem}"
        for skill in skills
        for problem in validate(skill)
    ]
    if not skills:
        errors.append("No skill directories found in skills/.")
    print(f"Checked {len(skills)} skill directories with skills-ref.", flush=True)
    errors.extend(check_markdown())

    fixtures = sorted({test.parent for test in ROOT.glob("evals/*/fixture/test_*.py")})
    if not fixtures:
        errors.append("No unit tests found in evaluation fixtures.")
    for error in errors:
        print(error, file=sys.stderr)

    tests_passed = True
    for fixture in fixtures:
        print(f"Running unit tests in {fixture.relative_to(ROOT)}.", flush=True)
        result = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(fixture), "-v"],
            cwd=ROOT,
        )
        tests_passed &= result.returncode == 0
    return 0 if not errors and tests_passed else 1


if __name__ == "__main__":
    sys.exit(main())
