# SAS Code Extractor

[![tests](https://github.com/rahul21chavan/sas-code-extractor/actions/workflows/tests.yml/badge.svg)](https://github.com/rahul21chavan/sas-code-extractor/actions/workflows/tests.yml)

Python scripts that use regular expressions to split SAS programs into their building blocks and save them as JSON. This is useful as a first step when analyzing or migrating SAS code.

| Script | What it extracts |
|---|---|
| `sas.py` | `PROC SQL`, `DATA` steps, `PROC MEANS/PRINT/FREQ/TRANSPOSE`, and macros (saved to a separate JSON) |
| `sas_functions.py` | A wider set of PROC types, `DATALINES`, macros, `CALL EXECUTE` and SQL pass-through blocks |

## Usage

```bash
python sas.py examples/sample.sas blocks.json
python sas_functions.py examples/sample.sas functions.json
```

`sas.py` also writes each macro to its own `<name>_macro.json` next to the output file. No third-party packages are needed.

## Tests

```bash
pip install pytest
pytest -q
```

## License

[MIT](LICENSE)
