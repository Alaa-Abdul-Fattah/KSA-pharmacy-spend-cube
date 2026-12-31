# Spend Cube Business Problems and Solutions

**KSA pharmacy catalog · 1,200 SKUs · SAR 28.8 million · synthetic practice dataset**

The data covers 12 months of demand, unit cost, suppliers, lead times and shelf life. It has no on-hand stock, order or delivery history, so these are priorities for action, not proven savings.

## Priority business problems

| # | Problem | Evidence | Manager's question | Why it matters in pharmacy and skincare |
|---|---|---|---|---|
| 1 | Single-source concentration | SKU0953 is 8.1% of spend (SAR 2.33 million), only from S04, 30-day lead time. 87 SKUs have one supplier (22.6% of spend). | What stops selling if S04 fails or is late? | Qualifying a new source for regulated products takes time |
| 2 | Variable and intermittent demand on high-value items | AY is 39.0% of spend. AZ is 18.2% (63 SKUs), all with zero-demand months. | How much safety stock do we need, and will it expire? | Too little causes stock-outs; too much causes write-offs |
| 3 | Buyer time spread over low-value items | Non-Critical: 520 SKUs (43%), 10.3% of spend | Where is buyer time wasted? | Time is needed for supply-risk items |

## Solutions

### 1. Single-source concentration
- Qualify a second source for SKU0953, then for the next largest single-source A items.
- Once qualified, consider a 70/30 or 80/20 split, with service levels agreed with each supplier.
- Until then, agree a supplier-held buffer or raise safety stock within shelf-life limits, and record the risk.
- **KPIs:** OTIF, stock-out rate, working capital.

### 2. Variable and intermittent demand
- **AY:** exponential smoothing, tested against a naive baseline.
- **AZ:** Croston or SBA, frequent review, no large buffers on short shelf-life items.
- **AX:** EOQ or fixed-interval review with lower safety stock.
- Apply FEFO, and seek return-to-vendor or consignment terms where expiry risk is high.
- **KPIs:** MAE%, Bias%, expiry write-off, inventory turns.

### 3. Low-value items
- **Non-Critical:** automated reorder points or vendor-managed inventory, and consolidated orders.
- **Bottleneck** (418 SKUs, 9.7% of spend) is not tail spend to automate away: line up backup suppliers and hold buffers where shelf life allows.
- **KPIs:** POs per buyer, stock-out rate, working capital.

## Further points
- 86 A items have lead times of 30 days or more.
- 25 A items have a shelf life under 24 months.
- 253 SKUs have six or more months with no demand.
