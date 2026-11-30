from pathlib import Path

from customer_churn.data.visualization import (
    plot_churn_distribution,
    plot_monthly_charges_by_churn,
    plot_tenure_distribution,
)

from customer_churn.data.exploration import (
    inspect_data_quality,
    inspect_dataset,
    inspect_feature_types,
    load_dataset,
)


def main() -> None:
    dataset_path = Path("data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")

    df = load_dataset(dataset_path)

    inspect_dataset(df)
    inspect_data_quality(df)
    inspect_feature_types(df)

    reports_dir = Path("reports")

    plot_churn_distribution(df, reports_dir)
    plot_tenure_distribution(df, reports_dir)
    plot_monthly_charges_by_churn(df, reports_dir)

    print("\nEDA charts saved in reports/")


if __name__ == "__main__":
    main()
