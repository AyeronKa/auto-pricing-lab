from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
SOURCES = {"freq": 41214, "sev": 41215}  # OpenML ids


def load(name):
    path = DATA / f"{name}.parquet"
    if not path.exists():
        from sklearn.datasets import fetch_openml

        DATA.mkdir(exist_ok=True)
        df = fetch_openml(data_id=SOURCES[name], as_frame=True).frame
        df.to_parquet(path)
    return pd.read_parquet(path)


if __name__ == "__main__":
    for name in SOURCES:
        print(name, load(name).shape)