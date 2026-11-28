# Regex Pattern Check

Compile-check one or more Python `re` patterns and report validity plus capture-group counts. Patterns are never matched against data and are not echoed in output. Python 3.11+; standard library only.

## Usage

```powershell
python regex_pattern_check.py '\\d+' '(?P<name>[a-z]+)'
python regex_pattern_check.py --ignore-case --multiline '^error: (.+)$'
python -m unittest discover -s tests -v
```

Optional flags map to Python `re.IGNORECASE`, `re.MULTILINE`, `re.DOTALL`, and `re.VERBOSE`. Compilation follows the Python version used to run the command. This tool does not check performance against input text, matching behavior, or compatibility with other regex engines.

Exit codes: `0` all patterns compile, `1` one or more are invalid.

## License

MIT. See [LICENSE](LICENSE).
