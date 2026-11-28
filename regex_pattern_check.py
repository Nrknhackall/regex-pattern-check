"""Compile-check Python regular expression patterns without matching input data."""
from __future__ import annotations
import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass

@dataclass
class PatternResult:
    index: int
    valid: bool
    group_count: int
    named_group_count: int
    error_position: int | None = None
    issue: str = ''

@dataclass
class Report:
    patterns: list[PatternResult]

def check_patterns(patterns: list[str], flags: int = 0) -> Report:
    results = []
    for index, pattern in enumerate(patterns, 1):
        try:
            compiled = re.compile(pattern, flags)
        except re.error as exc:
            results.append(PatternResult(index, False, 0, 0, getattr(exc, 'pos', None), 'invalid_pattern'))
        except (ValueError, OverflowError):
            results.append(PatternResult(index, False, 0, 0, None, 'invalid_pattern'))
        else:
            results.append(PatternResult(index, True, compiled.groups, len(compiled.groupindex)))
    return Report(results)

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Compile-check Python re patterns without running matches.')
    parser.add_argument('pattern', nargs='+')
    parser.add_argument('--ignore-case', action='store_true')
    parser.add_argument('--multiline', action='store_true')
    parser.add_argument('--dotall', action='store_true')
    parser.add_argument('--verbose', action='store_true')
    args = parser.parse_args(argv)
    flags = 0
    if args.ignore_case: flags |= re.IGNORECASE
    if args.multiline: flags |= re.MULTILINE
    if args.dotall: flags |= re.DOTALL
    if args.verbose: flags |= re.VERBOSE
    report = check_patterns(args.pattern, flags)
    print(json.dumps(asdict(report), ensure_ascii=False, indent=2))
    return 1 if any(not pattern.valid for pattern in report.patterns) else 0

if __name__ == '__main__':
    raise SystemExit(main())
