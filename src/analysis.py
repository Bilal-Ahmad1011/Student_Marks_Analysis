"""Reusable functions for the student marks analysis project."""

from pathlib import Path

import numpy as np
import pandas as pd


def load_student_data(path: str | Path) -> pd.DataFrame:
    """Load a student dataset CSV from the given path."""
    return pd.read_csv(path)


def clean_missing_values(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with numeric gaps filled by medians and other gaps by modes."""
    cleaned_data = data.copy()
    numeric_columns = set(cleaned_data.select_dtypes(include=np.number).columns)
    missing_columns = cleaned_data.columns[cleaned_data.isna().any()]

    for column in missing_columns:
        if column in numeric_columns:
            fill_value = cleaned_data[column].median()
            if pd.isna(fill_value):
                raise ValueError(
                    f"Cannot fill '{column}' because it has no non-missing values."
                )
        else:
            modes = cleaned_data[column].mode()
            if modes.empty:
                raise ValueError(
                    f"Cannot fill '{column}' because it has no non-missing values."
                )
            fill_value = modes.iloc[0]

        cleaned_data[column] = cleaned_data[column].fillna(fill_value)

    return cleaned_data


def calculate_score_summary(
    data: pd.DataFrame, score_columns: list[str]
) -> pd.DataFrame:
    """Return rounded average, maximum, and minimum scores for each subject."""
    missing_columns = [column for column in score_columns if column not in data.columns]
    if missing_columns:
        raise ValueError(f"Score columns not found: {', '.join(missing_columns)}")

    return pd.DataFrame(
        {
            "Subject": [
                column.removesuffix(" score").title() for column in score_columns
            ],
            "Average Score": [
                round(data[column].mean(), 2) for column in score_columns
            ],
            "Maximum Score": [data[column].max() for column in score_columns],
            "Minimum Score": [data[column].min() for column in score_columns],
        }
    )
