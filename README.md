# Segment Balance Sheet Variance Analysis and RCA

**All data is simulated and seeded for reproducibility. No employer data is used, and no finding describes a real company.**

Six simulated balance sheet segments (USD 15,000m base), movement decomposed into volume, rate and FX, timing and accruals, reserve and estimates, and an unexplained residual against 0.5% materiality.

- Gross movement is 6.09% of base against 1.52% net.
- Volume explains 44.82% of gross movement; timing and accruals 17.77%, reserves 17.20%.
- Unexplained residual is 5.47% of gross movement, breaching materiality in 1 of 6 segments.

## Run
```bash
python3 analysis.py
```
Requires Python 3 with numpy and pandas. Outputs are written to `outputs/`.

## Method
Assumptions are stated in `analysis.py` and are illustrative, not calibrated to any real portfolio. Reconciliation framing follows standard account-reconciliation control practice (ageing, root-cause classification, preparer/reviewer substantiation).
