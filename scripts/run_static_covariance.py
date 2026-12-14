"""Static equal-weight basket variance on the Original validation window."""
from pathlib import Path
import argparse
import json
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from forecasting import RETURNS, split_dates, validate, file_hash
from portfolio_risk import basket_variance, sample_covariance


def run_static(input_path, output_path):
    frame = validate(pd.read_csv(input_path))
    masks = split_dates(frame)

    training_positions = np.flatnonzero(masks["train"])
    validation_positions = np.flatnonzero(masks["validation"])
    if not len(training_positions) or not len(validation_positions):
        raise ValueError("Training and validation rows are required")

    first_validation_position = int(validation_positions[0])
    initialization_end_position = first_validation_position - 2
    initialization_start_position = int(training_positions[0])

    initialization = frame.loc[
        initialization_start_position:initialization_end_position, RETURNS
    ]
    complete_initialization = initialization.dropna(how="any")

    validation = frame.loc[masks["validation"], ["date", *RETURNS]].copy()
    complete_validation = validation.dropna(subset=RETURNS)

    if len(complete_initialization) < 2:
        raise ValueError("At least two complete initialization rows are required")
    if complete_validation.empty:
        raise ValueError("No complete validation rows are available")

    covariance = sample_covariance(complete_initialization.to_numpy())
    weights = np.full(len(RETURNS), 1.0 / len(RETURNS))
    variance = basket_variance(covariance, weights)

    basket_returns = complete_validation[RETURNS].to_numpy() @ weights
    basket_return_squared = np.square(basket_returns)

    results = pd.DataFrame({
        "date": complete_validation["date"].dt.strftime("%Y-%m-%d"),
        "static_variance": np.full(len(complete_validation), variance),
        "basket_return_squared": basket_return_squared,
    })

    mae = float(np.mean(np.abs(
        results["static_variance"] - results["basket_return_squared"]
    )))

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(output_path, index=False)

    manifest = {
        "method": "static sample covariance",
        "covariance_ddof": 1,
        "series_order": RETURNS,
        "weights": weights.tolist(),
        "initialization_start": frame.loc[
            initialization_start_position, "date"
        ].date().isoformat(),
        "initialization_end": frame.loc[
            initialization_end_position, "date"
        ].date().isoformat(),
        "initialization_rows": int(len(complete_initialization)),
        "initialization_rows_excluded_missing": int(
            len(initialization) - len(complete_initialization)
        ),
        "validation_start": results["date"].iloc[0],
        "validation_end": results["date"].iloc[-1],
        "validation_rows": int(len(results)),
        "validation_rows_excluded_missing": int(
            len(validation) - len(complete_validation)
        ),
        "static_variance": variance,
        "mae_vs_squared_basket_return": mae,
        "test_status": "withheld; not scored",
        "annualized": False,
        "input_sha256": file_hash(input_path),
    }

    manifest_path = output_path.with_suffix(".manifest.json")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return results, manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/processed/checkpoint.csv"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/week2/static_predictions.csv"),
    )
    args = parser.parse_args()

    results, manifest = run_static(args.input, args.output)
    print(f"Rows: {len(results)}")
    print(f"Static variance: {manifest['static_variance']:.12g}")
    print(f"MAE vs squared basket return: "
          f"{manifest['mae_vs_squared_basket_return']:.12g}")
    print(f"Predictions: {args.output}")
    print(f"Manifest: {args.output.with_suffix('.manifest.json')}")
