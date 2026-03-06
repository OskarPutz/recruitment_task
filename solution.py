import re
import pandas as pd


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame([])

    match = re.fullmatch(r'\s*([a-zA-Z_]+)\s*([+\-*])\s*([a-zA-Z_]+)\s*', role)
    if not match:
        return pd.DataFrame([])

    col_a, operator, col_b = match.group(1), match.group(2), match.group(3)

    if col_a not in df.columns or col_b not in df.columns:
        return pd.DataFrame([])

    for col in df.columns:
        if not re.fullmatch(r'[a-zA-Z_]+', str(col)):
            return pd.DataFrame([])

    result = df.copy()
    if operator == '+':
        result[new_column] = df[col_a] + df[col_b]
    elif operator == '-':
        result[new_column] = df[col_a] - df[col_b]
    elif operator == '*':
        result[new_column] = df[col_a] * df[col_b]

    return result