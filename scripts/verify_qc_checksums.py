#!/usr/bin/env python3
"""Verify an explicitly supplied local SHA256SUMS file, without writing files.
核對明確指定的本機 SHA256SUMS 清單，不寫入檔案。
No data are uploaded; a pass is byte integrity only, not scientific validity.
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys


def verify(root, manifest):
    root = root.resolve(strict=True)
    seen = set()
    passed = failed = 0
    for line_no, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})[ \t][ *](.+)", line)
        if not match:
            print(f"ERROR line {line_no}: malformed checksum record")
            failed += 1
            continue
        expected, name = match.groups()
        relative = Path(name)
        try:
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError("outside root")
            path = (root / relative).resolve(strict=True)
            if not path.is_relative_to(root) or not path.is_file():
                raise ValueError("outside root or not a file")
            if path in seen:
                raise ValueError("duplicate target")
            seen.add(path)
            digest = hashlib.sha256()
            with path.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    digest.update(chunk)
            if digest.hexdigest() != expected.lower():
                raise ValueError("SHA-256 mismatch")
            passed += 1
            print(f"PASS line {line_no}")
        except (OSError, ValueError) as exc:
            failed += 1
            print(f"FAIL line {line_no}: {type(exc).__name__}")
    print(f"Passed: {passed}; Failed: {failed}")
    return 0 if passed and not failed else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Authorized local evidence directory")
    parser.add_argument("manifest", type=Path, help="Explicit SHA256SUMS text file")
    args = parser.parse_args()
    try:
        return verify(args.root, args.manifest)
    except (OSError, UnicodeError) as exc:
        print(f"Verification unavailable: {type(exc).__name__}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
