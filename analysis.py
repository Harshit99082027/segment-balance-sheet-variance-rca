"""Project 2: Segment balance sheet variance analysis and RCA.

Simulated segment balances only. Decomposes month-on-month movement into
volume, rate/FX, timing/accruals, reserve/estimates and an unexplained
residual, then tests gross versus net movement and materiality of the residual.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent / "outputs"
segments = ["Cardmember receivables", "Merchant payables", "Loans and advances",
            "Deposits", "Borrowings", "Other assets"]
base = np.array([4200, 1800, 2600, 3100, 2400, 900], dtype=float)  # USD m, simulated
drivers_pct = {
    "Volume": [3.8, 2.6, 4.4, 1.9, 0.8, 1.2],
    "Rate and FX": [-0.7, 0.4, -0.5, 0.9, -1.6, 2.1],
    "Timing and accruals": [1.1, -2.8, 0.6, -0.4, 0.3, -3.4],
    "Reserve and estimates": [-1.9, 0.0, -2.7, 0.0, 0.0, 0.8],
    "Unexplained": [0.35, -0.22, 0.48, -0.31, 0.18, -0.55],
}
rows = []
for i, seg in enumerate(segments):
    row = {"segment": seg, "base_usd_m": base[i]}
    for driver, pcts in drivers_pct.items():
        row[driver + " (USD m)"] = round(base[i] * pcts[i] / 100, 2)
        row[driver + " (% of base)"] = pcts[i]
    row["net_change_usd_m"] = round(sum(base[i] * p[i] / 100 for p in drivers_pct.values()), 2)
    row["gross_movement_usd_m"] = round(sum(abs(base[i] * p[i] / 100) for p in drivers_pct.values()), 2)
    row["net_change_pct"] = round(100 * row["net_change_usd_m"] / base[i], 2)
    row["gross_movement_pct"] = round(100 * row["gross_movement_usd_m"] / base[i], 2)
    row["unexplained_breaches_0.5pct_materiality"] = bool(abs(drivers_pct["Unexplained"][i]) > 0.5)
    rows.append(row)
df = pd.DataFrame(rows)
driver_gross = {d: round(float(np.sum(np.abs(base * np.array(p) / 100))), 2)
                for d, p in drivers_pct.items()}
total_gross = float(df.gross_movement_usd_m.sum())
summary = {
    "simulated_base_usd_m": float(base.sum()),
    "net_change_usd_m": round(float(df.net_change_usd_m.sum()), 2),
    "gross_movement_usd_m": round(total_gross, 2),
    "net_change_pct_of_base": round(100 * df.net_change_usd_m.sum() / base.sum(), 2),
    "gross_movement_pct_of_base": round(100 * total_gross / base.sum(), 2),
    "driver_gross_usd_m": driver_gross,
    "driver_gross_share_pct": {d: round(100 * v / total_gross, 2) for d, v in driver_gross.items()},
    "unexplained_gross_share_pct": round(100 * driver_gross["Unexplained"] / total_gross, 2),
    "segments_breaching_unexplained_materiality": df.loc[
        df["unexplained_breaches_0.5pct_materiality"], "segment"].tolist(),
    "merchant_payables_net_pct": float(df.loc[df.segment == "Merchant payables", "net_change_pct"].iloc[0]),
    "merchant_payables_gross_pct": float(df.loc[df.segment == "Merchant payables", "gross_movement_pct"].iloc[0]),
}
OUT.mkdir(exist_ok=True)
df.to_csv(OUT / "p2_segment_variance.csv", index=False)
(OUT / "p2_summary.json").write_text(json.dumps(summary, indent=2))
print(json.dumps(summary, indent=2))
print(df[["segment", "base_usd_m", "net_change_pct", "gross_movement_pct"]].to_string(index=False))
