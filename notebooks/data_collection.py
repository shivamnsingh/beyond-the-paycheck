"""Data collection layer: download BCB SGS series and save them unchanged."""
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados"

# code: (borrower group, days-overdue bucket)
SERIES = {
    21116: ("private", "90+"),
    21117: ("public", "90+"),
    21118: ("inss", "90+"),
    21119: ("total_payroll", "90+"),
    21037: ("private", "15-90"),
    21038: ("public", "15-90"),
    21039: ("inss", "15-90"),
    21040: ("total_payroll", "15-90"),
}


def download(code, attempts=3):
    """Return the API's JSON records, retrying temporary failures."""
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(
                URL.format(code=code), params={"formato": "json"}, timeout=30
            )
            response.raise_for_status()
            return response.json()
        except (requests.RequestException, ValueError):
            if attempt == attempts:
                raise
            time.sleep(2 * attempt)


def validate(records):
    """Fail loudly on empty or malformed data; return the parsed dates."""
    if not isinstance(records, list) or not records:
        raise ValueError("empty or unexpected response")
    df = pd.DataFrame(records)
    dates = pd.to_datetime(df["data"], format="%d/%m/%Y")
    pd.to_numeric(df["valor"])
    if dates.duplicated().any():
        raise ValueError("duplicate dates")
    return dates


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    manifest, failed = [], []

    for code, (group, bucket) in SERIES.items():
        try:
            records = download(code)
            dates = validate(records)
        except Exception as error:
            print(f"FAILED {code}: {error}")
            failed.append(code)
            continue

        path = RAW_DIR / f"sgs_{code}.json"
        path.write_text(json.dumps(records, indent=2), encoding="utf-8")
        manifest.append({
            "code": code,
            "borrower_group": group,
            "bucket": bucket,
            "rows": len(records),
            "first_month": dates.min().date(),
            "last_month": dates.max().date(),
            "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        })
        print(f"OK {code} {group} {bucket}: {len(records)} rows, to {dates.max():%b %Y}")

    pd.DataFrame(manifest).to_csv(RAW_DIR / "manifest.csv", index=False)
    if failed:
        raise SystemExit(f"Incomplete run, failed series: {failed}")


if __name__ == "__main__":
    main()