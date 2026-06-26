from pathlib import Path
import sys

import pandas as pd


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "08_datalens"


def load_data() -> dict[str, pd.DataFrame]:
    return {
        "runs": pd.read_csv(DATA / "synthesis_runs.csv"),
        "pains": pd.read_csv(DATA / "pains.csv"),
        "funnel": pd.read_csv(DATA / "funnel.csv"),
        "unit": pd.read_csv(DATA / "unit_economics.csv"),
        "revenue": pd.read_csv(DATA / "revenue_model.csv"),
    }


def build_summary(runs: pd.DataFrame) -> pd.DataFrame:
    manual_time = runs.loc[runs["method"] == "manual", "time_min"].mean()
    ai_time = runs.loc[runs["method"] == "ai", "time_min"].mean()
    ai = runs[runs["method"] == "ai"]

    metrics = [
        ("Manual time per interview", f"{manual_time:.1f} min"),
        ("AI time per interview", f"{ai_time:.1f} min"),
        ("Time saved", f"{(manual_time - ai_time) / manual_time:.1%}"),
        ("AI recall", f"{ai['recall_pct'].mean():.1f}%"),
        ("AI precision", f"{ai['precision_pct'].mean():.1f}%"),
        (
            "Hallucination rate",
            f"{ai['hallucination_flags'].sum() / ai['themes_found'].sum():.1%}",
        ),
        ("AI hypotheses per interview", f"{ai['hypotheses'].mean():.1f}"),
    ]
    return pd.DataFrame(metrics, columns=["Metric", "Value"])


def main() -> None:
    data = load_data()
    print("\nCustDev Copilot: key metrics\n")
    print(build_summary(data["runs"]).to_string(index=False))

    print("\nTop pains by priority score\n")
    pains = data["pains"].copy()
    pains["priority_score"] = pains["frequency"] * pains["severity"]
    cols = ["theme_id", "theme_name", "cluster", "priority_score"]
    print(pains.sort_values("priority_score", ascending=False)[cols].to_string(index=False))

    print("\nMRR by month\n")
    mrr = data["revenue"].groupby("month", as_index=False)["mrr"].sum()
    print(mrr.to_string(index=False))


if __name__ == "__main__":
    main()
