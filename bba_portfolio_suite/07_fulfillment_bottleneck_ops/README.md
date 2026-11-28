# PRJ-07: E-Commerce Fulfillment Bottleneck, Pareto & M/M/1 Queueing Analysis

**Domain:** Operations & Supply Chain  
**Target Roles:** Operations Analyst, Area Manager (Amazon), Supply Chain Associate, Process Excellence Trainee  
**Target Companies:** Amazon, Flipkart, Delhivery, Swiggy, Zomato, Zepto, DHL  
**Dataset:** `fulfillment_orders_3000.csv (3,000 Timestamped Order Fulfillment Logs)`  

## Business Problem
During peak festive sale volume, an e-commerce fulfillment network's On-Time In-Full (OTIF) delivery rate slipped sharply, spiking WISMO support tickets and COD returns.

## Deliverable Files in This Folder
- [`fulfillment_orders_3000.csv`](./fulfillment_orders_3000.csv)
- [`07_Fulfillment_Bottleneck_Analysis.xlsx`](./07_Fulfillment_Bottleneck_Analysis.xlsx)
- [`07_COO_Fulfillment_Turnaround_Memo.pdf`](./07_COO_Fulfillment_Turnaround_Memo.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 3,000 orders decomposed across Pick, Pack, Linehaul & Last-Mile SLA stages
- Pareto analysis + M/M/1 utilization ratio (rho < 1.0) proving picking shift congestion
- Staggered shift + Fast-Moving Zone slotting lifts projected OTIF above 94%

## 30-Second Interview Elevator Pitch
> I diagnosed OTIF fulfillment SLA drops across 3,000 orders using stage-level timestamp analytics, Pareto charts, and M/M/1 queueing math. Proving that internal warehouse picking during peak shift handoffs caused the majority of delays — not external couriers — I designed staggered shifts and velocity slotting.

## 3-Minute Walkthrough
Step 1: Computed stage durations (Pick, Pack, Linehaul, Last-Mile) and SLA breach shares across 3,000 order logs. Step 2: Applied Pareto 80/20 breakdown and M/M/1 Markov queueing equations to quantify exponential wait-time spikes as utilization approaches 90%+. Step 3: Built an Excel Operations Control Tower with Fishbone/5-Whys RCA, Carrier SLA scorecards, and staggered shift ROI.

## Top 5 Interview Cross-Examination Q&As
1. **Explain why wait time explodes non-linearly near 90% warehouse utilization.**  
   In M/M/1 queueing, Wq = rho / (mu * (1 - rho)). As utilization rho -> 1, the denominator approaches zero, causing queue wait times to blow up exponentially.
2. **What does OTIF measure and why is it superior to On-Time Delivery?**  
   On-Time In-Full requires both meeting the promised delivery window AND delivering 100% of ordered items without missing/damaged units.
3. **Walk through the 5 Whys on warehouse picking delays.**  
   1. Orders missed carrier cutoff -> 2. Pick stage took 3x SLA -> 3. Pickers crowded same aisle -> 4. High-velocity SKUs scattered randomly -> 5. No ABC slotting policy.
4. **How do you evaluate third-party logistics (3PL) carriers?**  
   Scorecard combining OTIF %, First-Attempt Delivery Rate (FADR), COD Return/RTO %, Damage Claim Rate, and Cost per Shipment.
5. **Difference between Lean and Six Sigma in fulfillment?**  
   Lean eliminates non-value-adding waste (walking, waiting, over-handling); Six Sigma reduces process variation and defects (<3.4 DPMO).
