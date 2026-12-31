"""Rebuild the classification from data/items.csv and print the headline numbers."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
MONTHS = [f"m{i:02d}" for i in range(1, 13)]

# Planning assumptions (not in the data)
Z_BY_ABC = {"A": 1.65, "B": 1.28, "C": 1.04}
HOLDING_RATE = 0.25  # annual, share of unit cost
ORDER_COST_SAR = 150.0  # per purchase order


def classify(df):
    df = df.copy()
    df["annual_demand_qty"] = df[MONTHS].sum(axis=1)
    df["annual_spend_sar"] = df["annual_demand_qty"] * df["unit_cost_sar"]
    df = df.sort_values("annual_spend_sar", ascending=False, kind="stable")

    cum = df["annual_spend_sar"].cumsum() / df["annual_spend_sar"].sum()
    df["ABC"] = np.select([cum <= 0.80, cum <= 0.95], ["A", "B"], "C")

    mean = df[MONTHS].mean(axis=1)
    std = df[MONTHS].std(axis=1, ddof=1)
    cov = std / mean.replace(0, np.nan)  # no demand -> no COV -> Z
    df["XYZ"] = np.select([cov <= 0.25, cov <= 0.50], ["X", "Y"], "Z")

    impact = df["ABC"] == "A"
    risk = (df["n_qualified_suppliers"] <= 2) | (df["lead_time_days"] >= 30)
    df["kraljic_quadrant"] = np.select(
        [impact & risk, impact, risk],
        ["Strategic", "Leverage", "Bottleneck"],
        "Non-Critical",
    )

    # Safety stock assumes a fixed lead time (the data has no lead-time history).
    # The normal approximation is weak for intermittent (Z) items.
    lead_months = df["lead_time_days"] / 30.4375
    df["safety_stock_units"] = np.ceil(df["ABC"].map(Z_BY_ABC) * std * np.sqrt(lead_months))
    df["eoq_units"] = np.ceil(
        np.sqrt(2 * df["annual_demand_qty"] * ORDER_COST_SAR / (df["unit_cost_sar"] * HOLDING_RATE))
    )
    return df


def summarise(df, column):
    g = df.groupby(column)["annual_spend_sar"].agg(skus="count", spend_sar="sum")
    g["sku_pct"] = g["skus"] / len(df) * 100
    g["spend_pct"] = g["spend_sar"] / df["annual_spend_sar"].sum() * 100
    return g.round(2)


def main():
    df = classify(pd.read_csv(ROOT / "data" / "items.csv"))
    total = df["annual_spend_sar"].sum()
    single = df[df["n_qualified_suppliers"] == 1]

    print(f"SKUs: {len(df):,}   Spend: SAR {total:,.0f}")
    print(f"Single-source SKUs: {len(single)} ({single['annual_spend_sar'].sum() / total:.1%} of spend)")
    print("Largest item:")
    print(df.head(1)[["item_id", "annual_spend_sar", "n_qualified_suppliers",
                      "primary_supplier_id", "lead_time_days"]].to_string(index=False))

    parts = []
    for column in ["ABC", "XYZ", "kraljic_quadrant"]:
        table = summarise(df, column)
        print(f"\n{table}")
        parts.append(table.rename_axis("segment").reset_index().assign(dimension=column))
    df["ABC_XYZ"] = df["ABC"] + df["XYZ"]
    print(f"\n{summarise(df, 'ABC_XYZ')}")

    pd.concat(parts).to_csv(ROOT / "data" / "segment_summary.csv", index=False)
    df.to_csv(ROOT / "data" / "items_policy.csv", index=False)


if __name__ == "__main__":
    main()
