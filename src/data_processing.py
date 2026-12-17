
import pandas as pd


REQUIRED_COLUMNS = [
    "question_id",
    "subject",
    "question",
    "unit",
    "bloom_level",
    "marks",
    "paper_year",
    "source_url"
]


def load_dataset(file_path):
    """Load the question dataset from a CSV file."""

    df = pd.read_csv(file_path)

    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing columns: {sorted(missing)}"
        )

    return df


def clean_dataset(df):
    """Clean and validate basic question data."""

    df = df.copy()

    df["question"] = df["question"].fillna("").str.strip()
    df["subject"] = df["subject"].fillna("").str.strip()

    df = df[df["question"] != ""]

    df = df.drop_duplicates(subset=["question"])

    return df


def show_dataset_summary(df):
    """Display basic dataset information."""

    print("Total questions:", len(df))

    print("\nQuestions per subject:")
    print(df["subject"].value_counts())

    print("\nBloom level distribution:")
    print(df["bloom_level"].value_counts())
