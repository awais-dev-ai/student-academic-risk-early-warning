"""Download the UCI Student Performance dataset (student-mat.csv).

The dataset is also committed in data/raw/, so this script is only needed to
reproduce it from the original source:

    python scripts/download_data.py
"""

import shutil
import tempfile
import zipfile
from pathlib import Path
from urllib.request import urlretrieve

URL = "https://archive.ics.uci.edu/static/public/320/student+performance.zip"
ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data" / "raw" / "student-mat.csv"


def main() -> None:
    if DEST.exists():
        print(f"Already present: {DEST}")
        return

    with tempfile.TemporaryDirectory() as tmp:
        outer_zip = Path(tmp) / "student_performance.zip"
        print(f"Downloading {URL} ...")
        urlretrieve(URL, outer_zip)

        # The archive nests a second zip (student.zip) that holds the CSV files.
        with zipfile.ZipFile(outer_zip) as outer:
            inner_zip = Path(tmp) / "student.zip"
            inner_zip.write_bytes(outer.read("student.zip"))

        with zipfile.ZipFile(inner_zip) as inner:
            member = next(n for n in inner.namelist() if n.endswith("student-mat.csv"))
            DEST.parent.mkdir(parents=True, exist_ok=True)
            with inner.open(member) as src, open(DEST, "wb") as dst:
                shutil.copyfileobj(src, dst)

    print(f"Saved {DEST}")


if __name__ == "__main__":
    main()
