from pathlib import Path
import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Return the csv dataframe: Return None if exception is found"""
    try:
        if not isinstance(path, str):
            raise TypeError(f"Path must be a str, got {type(path).__name__}")

        p = Path(path)
        if not p.exists():
            print("FileNotFoundError: file is not found")
            return None
        if p.is_dir():
            print("IsADirectoryError: path is a directory")
            return None
        if p.suffix.lower() != '.csv':
            print("Error: not a csv file")
            return None

        df = pd.read_csv(path)

    except (IsADirectoryError,
            FileNotFoundError,
            PermissionError,
            pd.errors.EmptyDataError,
            pd.errors.ParserError,
            UnicodeDecodeError,
            TypeError) as e:
        print(f"{type(e).__name__}: {e}")
        return None

    print("Loading dataset of dimensions", df.shape)
    return df
