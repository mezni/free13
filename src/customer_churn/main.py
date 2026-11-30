from pathlib import Path

from customer_churn.data.cleaning import (
    clean_dataset,
    load_raw_dataset,
    save_clean_dataset,
)
from customer_churn.data.quality_report import (
    generate_quality_report,
)


def main() -> None:
    raw_path = Path("data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")

    interim_path = Path("data/interim/customer_churn_cleaned.csv")

    raw_df = load_raw_dataset(raw_path)

    print("Raw dataset loaded.")
    print(f"Raw shape: {raw_df.shape}")

    cleaned_df = clean_dataset(raw_df)

    save_clean_dataset(cleaned_df, interim_path)

    generate_quality_report(raw_df, cleaned_df)

    print(f"\nCleaned dataset saved to: {interim_path}")


if __name__ == "__main__":
    main()
