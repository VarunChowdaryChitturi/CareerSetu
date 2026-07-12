import pandas as pd

def _read_any(filepath):
    """
    Tries to read as a real Excel file first.
    Falls back to CSV/text reading if the file is actually plain text
    (e.g. a CSV or Google Sheets export saved with a .xlsx extension).
    Tries multiple encodings since Windows-saved CSVs are often not UTF-8.
    """
    try:
        return pd.read_excel(filepath)
    except Exception:
        for encoding in ["utf-8", "cp1252", "latin-1"]:
            try:
                return pd.read_csv(filepath, sep=None, engine="python", encoding=encoding)
            except UnicodeDecodeError:
                continue
        raise ValueError(f"Could not read {filepath} with any known encoding.")

def load_pairs(filepath):
    """
    Reads any 2-column sheet as (pathway, value) pairs,
    using column POSITION not header name — so header wording doesn't matter.
    If a cell contains comma-separated values, splits them into separate rows,
    each tagged with the same pathway — prevents embedding dilution from blobs.
    Returns a list of dicts: [{"pathway": ..., "value": ...}, ...]
    """
    df = _read_any(filepath)
    df = df.dropna(how="all")

    pathway_col = df.columns[0]
    value_col = df.columns[1]

    pairs = []
    for _, row in df.iterrows():
        pathway = str(row[pathway_col]).strip()
        raw_value = str(row[value_col]).strip()
        if not pathway or not raw_value or pathway.lower() == "nan" or raw_value.lower() == "nan":
            continue

        # split on comma, trim whitespace, skip empties
        split_values = [v.strip() for v in raw_value.split(",") if v.strip()]
        for value in split_values:
            pairs.append({"pathway": pathway, "value": value})

    return pairs


def load_class_lookup(filepath):
    """
    Reads the eligible-class sheet into a plain dict: {pathway: eligible_class(int)}
    Used for hard filtering later — never embedded.
    """
    pairs = load_pairs(filepath)
    lookup = {}
    for p in pairs:
        try:
            lookup[p["pathway"]] = int(p["value"])
        except ValueError:
            lookup[p["pathway"]] = None  # in case of bad data, flagged as unknown
    return lookup