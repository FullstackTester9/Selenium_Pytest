"""
Test data readers - CSV via the standard library `csv` module, Excel
via `openpyxl`, JSON via the standard library `json` module, and YAML
via `PyYAML`. No pandas dependency.

All four readers return the same shape of data - a list of dicts, one
per row/record - so tests can consume CSV, Excel, JSON, or YAML data
interchangeably.
"""

import csv
import json
import os

import yaml
from openpyxl import load_workbook

from utils.logger import get_logger

logger = get_logger(__name__)

TEST_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "test_data")


def _resolve_path(file_name: str) -> str:
    """Allow callers to pass either a bare file name (resolved against
    test_data/) or a full/relative path."""
    if os.path.isabs(file_name) or os.path.exists(file_name):
        return file_name
    return os.path.join(TEST_DATA_DIR, file_name)


def read_csv_data(file_name: str) -> list[dict]:
    """Read a CSV file from test_data/ and return a list of row dicts."""
    path = _resolve_path(file_name)
    logger.info(f"Reading CSV test data from: {path}")
    if not os.path.isfile(path):
        logger.error(f"CSV test data file not found: {path}")
        raise FileNotFoundError(path)
    try:
        with open(path, newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            records = [dict(row) for row in reader]
        logger.info(f"Loaded {len(records)} row(s) from {path}")
        return records
    except Exception as exc:
        logger.error(f"Failed to read CSV test data from {path}: {exc}")
        raise


def read_excel_data(file_name: str, sheet_name: str | None = None) -> list[dict]:
    """Read an Excel (.xlsx) file from test_data/ and return a list of row dicts.

    The first row of the sheet is treated as the header row. Pass
    sheet_name to target a specific sheet; defaults to the active sheet.
    """
    path = _resolve_path(file_name)
    logger.info(f"Reading Excel test data from: {path} (sheet={sheet_name or 'active'})")
    if not os.path.isfile(path):
        logger.error(f"Excel test data file not found: {path}")
        raise FileNotFoundError(path)
    try:
        workbook = load_workbook(filename=path, data_only=True, read_only=True)
        worksheet = workbook[sheet_name] if sheet_name else workbook.active

        rows = list(worksheet.iter_rows(values_only=True))
        workbook.close()

        if not rows:
            logger.info(f"No rows found in {path}")
            return []

        headers = rows[0]
        records = [dict(zip(headers, row)) for row in rows[1:]]
        logger.info(f"Loaded {len(records)} row(s) from {path}")
        return records
    except Exception as exc:
        logger.error(f"Failed to read Excel test data from {path}: {exc}")
        raise


def read_json_data(file_name: str) -> list[dict]:
    """Read a JSON file from test_data/ and return a list of row dicts.

    If the JSON root is a list, it is returned as-is (assumed to already
    be a list of records). If the root is a single object, it is wrapped
    in a one-item list, so the return shape always matches the other
    readers in this module.
    """
    path = _resolve_path(file_name)
    logger.info(f"Reading JSON test data from: {path}")
    if not os.path.isfile(path):
        logger.error(f"JSON test data file not found: {path}")
        raise FileNotFoundError(path)
    try:
        with open(path, encoding="utf-8") as json_file:
            data = json.load(json_file)
        records = data if isinstance(data, list) else [data]
        logger.info(f"Loaded {len(records)} row(s) from {path}")
        return records
    except Exception as exc:
        logger.error(f"Failed to read JSON test data from {path}: {exc}")
        raise


def read_yaml_data(file_name: str) -> list[dict]:
    """Read a YAML file (.yaml/.yml) from test_data/ and return a list of row dicts.

    Same wrapping rule as read_json_data: a list root is returned as-is,
    a single mapping root is wrapped in a one-item list.
    """
    path = _resolve_path(file_name)
    logger.info(f"Reading YAML test data from: {path}")
    if not os.path.isfile(path):
        logger.error(f"YAML test data file not found: {path}")
        raise FileNotFoundError(path)
    try:
        with open(path, encoding="utf-8") as yaml_file:
            data = yaml.safe_load(yaml_file)
        records = data if isinstance(data, list) else [data]
        logger.info(f"Loaded {len(records)} row(s) from {path}")
        return records
    except Exception as exc:
        logger.error(f"Failed to read YAML test data from {path}: {exc}")
        raise


def read_test_data(file_name: str, sheet_name: str | None = None) -> list[dict]:
    """Convenience dispatcher: pick the right reader based on file extension."""
    ext = os.path.splitext(file_name)[1].lower()
    if ext == ".csv":
        return read_csv_data(file_name)
    elif ext in (".xlsx", ".xls"):
        return read_excel_data(file_name, sheet_name=sheet_name)
    elif ext == ".json":
        return read_json_data(file_name)
    elif ext in (".yaml", ".yml"):
        return read_yaml_data(file_name)
    else:
        raise ValueError(f"Unsupported test data file type: {ext}")
