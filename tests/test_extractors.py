import json
from pathlib import Path

from sas import extract_sas_blocks_from_file
from sas_functions import extract_sas_functions

SAMPLE = Path(__file__).resolve().parent.parent / "examples" / "sample.sas"


def keys(blocks):
    return [next(iter(b)) for b in blocks]


def test_extract_blocks_finds_each_step(tmp_path):
    out = tmp_path / "blocks.json"
    blocks = extract_sas_blocks_from_file(str(SAMPLE), str(out))
    found = keys(blocks)
    assert "proc_sql" in found
    assert "data_step" in found
    assert "proc_means" in found
    assert "proc_freq" in found
    assert json.loads(out.read_text()) == blocks


def test_macro_saved_to_its_own_file(tmp_path):
    out = tmp_path / "blocks.json"
    extract_sas_blocks_from_file(str(SAMPLE), str(out))
    macro = json.loads((tmp_path / "report_macro.json").read_text())
    assert macro["macro"].lower().startswith("%macro report")
    assert macro["macro"].lower().endswith("%mend report;")


def test_missing_file_returns_none(tmp_path):
    assert extract_sas_blocks_from_file(str(tmp_path / "nope.sas"), str(tmp_path / "o.json")) is None


def test_extract_functions(tmp_path):
    out = tmp_path / "functions.json"
    functions = extract_sas_functions(str(SAMPLE), str(out))
    found = keys(functions)
    assert {"macro", "data_step", "proc_sql", "proc_means", "proc_freq"} <= set(found)
    assert json.loads(out.read_text()) == functions
