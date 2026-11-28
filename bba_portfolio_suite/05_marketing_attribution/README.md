# PRJ-05: 5-Model Multi-Touch Marketing Attribution & ROAS Budget Simulator

**Domain:** Performance Marketing & Growth  
**Target Roles:** Performance Marketing Analyst, Growth Associate, Media Strategist, Digital Marketing Lead  
**Target Companies:** Google, Meta, Meesho, CRED, Mamaearth, Nykaa, GroupM  
**Dataset:** `attribution_journeys_3000.csv (3,000 Multi-Touch Customer Journeys)`  

## Business Problem
A D2C brand runs Google Search, Instagram, YouTube, Email, and Influencer campaigns but relies solely on Last-Click attribution, starving upper-funnel discovery channels and misallocating ad spend.

## Deliverable Files in This Folder
- [`attribution_journeys_3000.csv`](./attribution_journeys_3000.csv)
- [`05_Marketing_Attribution_Simulator.xlsx`](./05_Marketing_Attribution_Simulator.xlsx)
- [`05_Media_Allocation_Brief.pdf`](./05_Media_Allocation_Brief.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 3,000 multi-touch paths compared across Last-Click, First-Click, Linear, Time-Decay & U-Shaped
- 100% revenue conservation across all 5 attribution models
- Budget reallocation simulator modeling marginal diminishing ROAS curves

## 30-Second Interview Elevator Pitch
> I evaluated 3,000 multi-touch customer journeys across 5 attribution models. Last-Click over-credited Google Search and Email while blinding the team to YouTube and Instagram discovery assists; applying Time-Decay and U-Shaped modeling enabled a budget rebalance lifting blended ROAS.

## 3-Minute Walkthrough
Step 1: Parsed ordered touchpoint sequences across 5 channels in Python, conserving 100% of conversion revenue under every model. Step 2: Contrasted Last-Click, First-Click, Linear, Exponential Time-Decay (7-day half-life), and Position-Based (40/20/40) credits. Step 3: Built an Excel ROAS budget-shift simulator accounting for diminishing marginal returns at higher spend.

## Top 5 Interview Cross-Examination Q&As
1. **Why is Last-Click attribution flawed for D2C brands?**  
   It gives 100% credit to the bottom-funnel closer (often branded search) and 0% to awareness video/social ads that generated demand.
2. **When would you choose Time-Decay over Linear attribution?**  
   When purchase cycles are short (3-14 days) and later touches genuinely exert stronger conversion influence than early impressions.
3. **Distinguish ROAS from Marketing ROI.**  
   ROAS = Ad Revenue / Ad Spend (ignores COGS/margins). ROI = (Gross Profit - Marketing Cost) / Marketing Cost.
4. **How do you validate attribution changes in production?**  
   Run Geo-Lift or Conversion Lift Holdout tests (incrementality experiments), because observational attribution only measures correlation.
5. **What is ad fatigue and how does it appear in your simulator?**  
   Rising CPM/CPA and falling CTR at scale cause marginal ROAS to drop below average ROAS — the exact signal to cap channel spend.
