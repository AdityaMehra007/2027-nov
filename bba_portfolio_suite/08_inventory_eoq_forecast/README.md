# PRJ-08: ABC-XYZ Inventory Classification, EOQ, Safety Stock & Forecasting

**Domain:** Inventory, Procurement & Demand Planning  
**Target Roles:** Demand Planner, Supply Chain Analyst, Procurement Trainee, Category Operations Associate  
**Target Companies:** Walmart Global Tech, Reliance Retail, Unilever, P&G, DMart, Asian Paints, Nestle  
**Dataset:** `sku_inventory_200.csv (200 SKUs with 12-Month Demand History)`  

## Business Problem
A multi-region FMCG distributor suffers simultaneous stockouts on top hero SKUs while tying up crores of working capital in slow-moving, erratic CZ dead stock.

## Deliverable Files in This Folder
- [`sku_inventory_200.csv`](./sku_inventory_200.csv)
- [`08_ABC_XYZ_EOQ_Forecast.xlsx`](./08_ABC_XYZ_EOQ_Forecast.xlsx)
- [`08_Working_Capital_Cash_Release_Memo.pdf`](./08_Working_Capital_Cash_Release_Memo.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 200 SKUs mapped into 9-box ABC (Value) x XYZ (Volatility) matrix
- Live Excel EOQ, Safety Stock (Z * sigma * sqrt(LT)) & Reorder Point calculators
- Dead-stock CZ liquidation + AX automated replenishment frees working capital

## 30-Second Interview Elevator Pitch
> I built an ABC-XYZ inventory optimization engine across 200 SKUs and 12 months of demand. Combining Economic Order Quantity, service-level Safety Stock formulas, and Exponential Smoothing forecasts eliminated hero AX stockouts while releasing trapped CZ dead-stock cash.

## 3-Minute Walkthrough
Step 1: Classified 200 SKUs by cumulative annual revenue (ABC) and demand Coefficient of Variation (XYZ). Step 2: Implemented live Excel formulas for EOQ = SQRT(2*D*S/H), Safety Stock = Z * sigma * SQRT(Lead Time), and Reorder Point. Step 3: Benchmarked Simple Exponential Smoothing (MAPE accuracy) and quantified carrying-cost savings from liquidating CZ SKUs.

## Top 5 Interview Cross-Examination Q&As
1. **Why combine XYZ with ABC instead of using ABC alone?**  
   ABC only tracks revenue importance; XYZ tracks demand predictability. An AZ item (high revenue, erratic demand) requires very different buffering than an AX steady staple.
2. **What trade-off does Economic Order Quantity (EOQ) optimize?**  
   EOQ minimizes total annual inventory cost by balancing fixed Ordering Costs (decreases with bigger batches) against Holding Costs (increases with bigger batches).
3. **What is the Bullwhip Effect and how do you dampen it?**  
   Small retail demand swings amplify up the supply chain due to batch ordering, promotions, and lead-time delays; dampened via POS data sharing, smaller lot sizes, and EDLP pricing.
4. **Why prefer MAPE or WAPE over raw MSE for BBA business stakeholders?**  
   Percentage errors (MAPE / Weighted APE) are scale-independent, letting executives compare forecast accuracy across high-volume and low-volume SKUs instantly.
5. **How does Lead Time variability affect Safety Stock?**  
   Both longer lead time and erratic supplier lead times increase buffer stock non-linearly under joint demand-and-supply variance formulas.
