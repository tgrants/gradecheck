#!/usr/bin/env python3

import re
import subprocess
import sys


ALLOWED_TYPES = {
	"feat",
	"fix",
	"refactor",
	"perf",
	"style",
	"test",
	"docs",
	"build",
	"ops",
	"chore",
}

PATTERN = re.compile(
	r"^(?P<type>[a-z]+)(\([^)]+\))?(!)?: (?P<description>.+)$"
)

def get_messages(commit_range: str) -> list[str]:
	result = subprocess.run(
		["git", "log", "--format=%s", commit_range],
		capture_output=True,
		text=True,
		check=True,
	)
	return result.stdout.splitlines()


def main() -> int:
	commit_range = sys.argv[1] if len(sys.argv) > 1 else "HEAD~1..HEAD"

	ok = True

	for message in get_messages(commit_range):
		match = PATTERN.fullmatch(message)

		if not match:
			print(f"Invalid commit message:\n  {message}")
			ok = False
			continue

		if match.group("type") not in ALLOWED_TYPES:
			print(f"Invalid commit type in:\n  {message}")
			ok = False

	return 0 if ok else 1


if __name__ == "__main__":
	raise SystemExit(main())
