from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
REPORTS = ROOT / "data" / "reports"
RESULTS = ROOT / "results"

TARGET = "historical_load_kw"


def read_checked_csv(path, columns):
    if not path.exists():
        raise FileNotFoundError(path)

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError(f"Empty file: {path.name}")

    for column in columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    if df[columns].isna().any().any():
        raise ValueError(f"Missing values: {path.name}")

    return df


def evaluate(actual, predicted, split, method):
    return {
        "Dataset": split,
        "Method": method,
        "Rows": len(actual),
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(
            mean_squared_error(actual, predicted)
        ),
        "R2": r2_score(actual, predicted)
    }


def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(parents=True, exist_ok=True)

    print("GENOPT - STEP 4 BASELINE COMPARISON")
    print("=" * 45)

    train = read_checked_csv(
        DATA / "train.csv",
        ["date", "hour", TARGET]
    )

    hourly_average = train.groupby("hour")[TARGET].mean()

    if set(hourly_average.index) != set(range(24)):
        raise ValueError("Training hours are incomplete")

    if not np.isfinite(train[TARGET]).all():
        raise ValueError("Invalid training demand")

    print("Training records:", len(train))
    print("\nHourly Average Baseline:")
    print(hourly_average.round(4))

    metrics = []
    differences = []

    for split in ["validation", "test"]:

        df = read_checked_csv(
            DATA / f"{split}.csv",
            ["date", "hour", TARGET]
        )

        saved = read_checked_csv(
            REPORTS / f"step3_{split}_predictions.csv",
            [
                "date",
                "hour",
                "actual_demand_kw",
                "predicted_demand_kw"
            ]
        )

        # Verify identical rows and actual values
        pd.testing.assert_frame_equal(
            df[["date", "hour"]].reset_index(drop=True),
            saved[["date", "hour"]].reset_index(drop=True)
        )

        if not np.allclose(
            df[TARGET],
            saved["actual_demand_kw"],
            rtol=0,
            atol=1e-9
        ):
            raise ValueError("Actual demand mismatch")

        actual = df[TARGET].to_numpy()
        baseline = df["hour"].map(hourly_average).to_numpy()
        ann = saved["predicted_demand_kw"].to_numpy()

        for values in [actual, baseline, ann]:
            if not np.isfinite(values).all():
                raise ValueError("Invalid numeric values")

        print(f"\n{split.upper()} ROW ALIGNMENT: PASSED")

        base_result = evaluate(
            actual, baseline, split, "Hourly Average"
        )

        ann_result = evaluate(
            actual, ann, split, "ANN"
        )

        metrics.extend([base_result, ann_result])

        for metric in ["MAE", "RMSE", "R2"]:
            differences.append({
                "Dataset": split,
                "Metric": metric,
                "Baseline": base_result[metric],
                "ANN": ann_result[metric],
                "ANN_minus_Baseline":
                    ann_result[metric] - base_result[metric]
            })

        paired = df[["date", "hour"]].copy()
        paired["actual_demand_kw"] = actual
        paired["baseline_prediction_kw"] = baseline
        paired["ann_prediction_kw"] = ann

        paired["baseline_absolute_error"] = np.abs(
            actual - baseline
        )

        paired["ann_absolute_error"] = np.abs(
            actual - ann
        )

        paired.to_csv(
            REPORTS / f"step4_{split}_paired_predictions.csv",
            index=False
        )

    metrics_df = pd.DataFrame(metrics)
    comparison_df = pd.DataFrame(differences)

    metrics_df.to_csv(
        REPORTS / "step4_baseline_metrics.csv",
        index=False
    )

    comparison_df.to_csv(
        REPORTS / "step4_comparison.csv",
        index=False
    )

    print("\nBASELINE VS ANN METRICS")
    print(metrics_df.round(4).to_string(index=False))

    print("\nSCORE DIFFERENCES")
    print(comparison_df.round(4).to_string(index=False))

    fig, axes = plt.subplots(2, 3, figsize=(13, 8))

    for i, split in enumerate(["validation", "test"]):
        subset = metrics_df[
            metrics_df["Dataset"] == split
        ]

        for j, metric in enumerate(["MAE", "RMSE", "R2"]):
            ax = axes[i, j]

            bars = ax.bar(
                subset["Method"],
                subset[metric],
                color=["orange", "steelblue"]
            )

            ax.bar_label(bars, fmt="%.4f", padding=3)
            ax.margins(y=0.2)
            ax.set_title(f"{split.title()} - {metric}")
            ax.set_ylabel(
                "Score" if metric == "R2" else "Error (kW)"
            )
            ax.grid(axis="y", alpha=0.3)

    fig.suptitle("GenOpt - Baseline vs ANN Comparison")
    plt.tight_layout()

    plt.savefig(
        RESULTS / "step4_baseline_vs_ann.png",
        dpi=200
    )

    plt.close(fig)

    print("\nAll comparison files saved.")
    print("STEP 4 BASELINE COMPARISON COMPLETED")


if __name__ == "__main__":
    main()
