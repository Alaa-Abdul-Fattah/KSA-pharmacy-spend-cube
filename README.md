# KSA Pharmacy Spend Cube and Sourcing Priorities

**1,200 SKUs · SAR 28.8 million annual spend · ABC-XYZ and Kraljic classification**

> Portfolio project on a **synthetic practice dataset**. It contains no real company, supplier or patient data.

![Spend cube dashboard](spend_cube_dashboard.png)


## Interactive Dashboard

View the live interactive version (Plotly charts):  
[**Open Pharma Portfolio Dashboard**](https://alaa-abdul-fattah.github.io/KSA-pharmacy-spend-cube/)

## Business question

A pharmacy and skincare catalog is managed as one undifferentiated list. Which items need supply protection, which need better forecasting, and which should take less buyer time?

## Method

| Step | Rule |
|---|---|
| ABC (annual spend) | Cumulative share: A up to 80%, B up to 95%, C the rest |
| XYZ (demand variability) | Coefficient of variation of 12 months: X ≤ 0.25, Y ≤ 0.50, Z above |
| Kraljic: profit impact | High = ABC class A |
| Kraljic: supply risk | High = 2 or fewer qualified suppliers, or lead time of 30 days or more |

Spend is annual demand quantity × unit cost. The thresholds are my own choices; changing them changes the segments.

## Findings

1. **One item carries a large single-source risk.** SKU0953 is 8.1% of spend (SAR 2.33 million), bought only from S04, with a 30-day lead time. In total, 87 SKUs have one qualified supplier and hold 22.6% of spend; 48 of them are A items.
2. **Most spend has variable demand.** AY items are 39.0% of spend and vary moderately, with no zero-demand months. AZ items (63 SKUs, 18.2%) are intermittent: all have at least one zero month and 55 have six or more.
3. **Many items, little value.** Non-Critical items are 520 SKUs (43%) and 10.3% of spend. Bottleneck items are another 418 SKUs (35%) and 9.7% of spend, but carry high supply risk.

## Recommended actions

| Priority | Segment | Action | KPI to track |
|---|---|---|---|
| 1 | SKU0953 and other single-source A items | Qualify a second source; meanwhile agree a supplier-held buffer or raise safety stock within shelf-life limits | OTIF, stock-out rate |
| 2 | AY | Forecast with exponential smoothing, tested against a naive baseline | MAE%, Bias% |
| 2 | AZ | Croston or SBA; review often; avoid large buffers on short shelf-life items | MAE%, Bias%, expiry write-off |
| 3 | Leverage (28.1% of spend) | Competitive tendering and volume contracts | Price variance, savings |
| 3 | Bottleneck | Secure supply: backup supplier, buffer where shelf life allows | Stock-out rate |
| 3 | Non-Critical | Automated reorder points or vendor-managed inventory; consolidate orders | POs per buyer |

One item (SKU0794) had no demand in 12 months and should be reviewed for delisting.

Details by problem: [Business Problems and Solutions](Spend%20Cube%20Business%20Problems%20%26%20Solutions.md).

## Limitations

- No on-hand stock, purchase-order or delivery data, so no realised savings or stock-out reduction can be claimed.
- Shelf life is a single value per category, so expiry risk cannot be compared between items in one category.
- Twelve months of demand cannot separate seasonality (for example Ramadan) from random variation.
- Safety stock assumes a fixed lead time. Service-level factors, holding rate (25%) and order cost (SAR 150) are assumptions.

## Run it

```bash
pip install -r requirements.txt
python spend_cube.py
```

## Files

| File | Content |
|---|---|
| `data/items.csv` | Input: 1,200 SKUs with 12 months of demand |
| `data/items_cleaned.csv` | Classified dataset |
| `spend_cube.py` | Rebuilds the classification, safety stock and EOQ |
| `Spend Cube Business Problems & Solutions.md` | Problems, evidence and actions |
| `index.html` | Interactive dashboard (needs an internet connection) |

Frameworks: Mandl, *Procurement Analytics*; Vandeput on forecasting and inventory.
