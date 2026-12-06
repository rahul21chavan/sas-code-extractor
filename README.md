# SAS Workbook: SAS Code Extraction Scripts

Python scripts that use regular expressions to split SAS programs into their building blocks and save them as JSON. This is useful as a first step when analyzing or migrating SAS code.

| Script | What it extracts |
|---|---|
| `sas.py` | `PROC SQL`, `DATA` steps, `PROC MEANS/PRINT/FREQ/TRANSPOSE`, and macros (saved to a separate JSON) |
| `Sas-Code-Extracted-Script.py` | A wider set of PROC types, `DATALINES`, macros, `CALL EXECUTE` and SQL pass-through blocks |

## Usage

Edit the file paths at the bottom of a script, then run:

```bash
python sas.py
```

No third-party packages are needed.

## License

[MIT](LICENSE)
