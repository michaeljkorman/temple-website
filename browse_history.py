#!/usr/bin/env python3

import subprocess
import sys
from bs4 import BeautifulSoup

path = sys.argv[1]

commits = subprocess.check_output(
    ["git", "log", "--format=%H %ad", "--date=short", "--", path],
    text=True
).splitlines()

for commit in commits:
    sha, date = commit.split(" ", 1)
    html = subprocess.check_output(
        ["git", "show", f"{sha}:{path}"],
        text=True,
        errors="replace"
    )

    soup = BeautifulSoup(html, "html.parser")
    body = soup.body or soup

    for tag in body(["script", "style", "svg"]):
        tag.decompose()

    text = body.get_text(" ", strip=True)

    print(f"\n{'='*80}\n{date} ({sha[:8]})\n{'='*80}")
    print(text)
