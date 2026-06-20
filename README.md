# Areca Plate Manufacturing — Business Feasibility Dashboard

A data-driven feasibility tool for first-time entrepreneurs considering an areca leaf plate manufacturing business. Built on real production and pricing data, this project answers three questions: **What will I earn? When do I break even? What can go wrong?**

---

## Problem Statement

Areca plate manufacturing is a growing micro-enterprise sector in Tamil Nadu, but first-time entrepreneurs typically have no structured way to evaluate the business before investing ₹3–5 lakhs. They don't know:

- Which sales channel (Purchase / Dealer / Retail) is most profitable
- How long it takes to recover their initial investment
- What risks — like raw material shortages — could derail their plans

This dashboard turns a real production worksheet into a decision-support tool.

---

## Data Source

Raw data is sourced from an actual production cost worksheet (Joanna Leaf Plates, 2025), covering single-shift output across 6 plate sizes and 3 business models. The dataset was restructured into a clean, row-and-column format and expanded across 12 months with realistic seasonal variation (areca leaf shortage modeled for June–August).

| File | Description |
|---|---|
| `data/Areca_Plate_Raw_Dataset.xlsx` | Raw sales, expenses, investment, and plate master data |
| `notebook/profit_analysis.py` | Python script — local/script version |
| `notebook/areca_plate_analysis_colab.py` | Google Colab notebook version with charts |

---

## Tools & Approach

**Python (Pandas)** — Data cleaning, monthly aggregation, profit calculation, break-even analysis, seasonal risk detection

**Power BI** — 4-page interactive dashboard with DAX measures for dynamic profit margin, cumulative profit, and break-even tracking

**Excel** — Source data structuring (flat, formula-free, analysis-ready format)

---

## Key Findings

- **Retail is the most profitable model** at ~27.8% margin, but Purchase model margin drops to single digits during shortage months
- **Raw material accounts for 71% of total monthly expenses** — the single biggest risk factor in this business
- **July shows a net loss** even in the best-performing model, driven entirely by seasonal areca leaf shortage and price spikes
- **Break-even takes ~10 months** under the Retail model with a ₹5.3 lakh investment; Purchase and Dealer models do not break even within the first year at current margins

---

## Dashboard Preview

| Page | Preview |
|---|---|
| 1. Investment Overview | ![Overview](images/home.png) |
| 2. Profit Comparison | ![Profit Comparison](images/profit_comparison.png) |
| 3. Risk & Drawbacks | ![Risk Analysis](images/risk_drawbacks.png) |
| 4. Recommendation | ![Recommendation](images/recommendation.png) |

---

## Business Recommendation

> If you're testing this business for the first time, start with the **Dealer model** — moderate risk, faster cash flow, and a chance to learn the business before committing fully. Move to **Retail** only after building a customer base that can absorb the June–August shortage season. Avoid relying solely on the **Purchase** model — margins are too thin to survive a bad season.

---

## How to Run

**Python analysis:**
```bash
pip install pandas numpy matplotlib seaborn openpyxl
python notebook/profit_analysis.py
```

**Power BI dashboard:**
1. Open `dashboard/Areca_Plate_Dashboard.pbix` in Power BI Desktop
2. Data sources point to the CSVs in `outputs/` — update file paths if needed via Transform Data
3. Click Refresh

---

## Next Steps

If this were a live product, the natural next step would be turning it into an interactive web calculator — letting entrepreneurs input their own local costs (rent, labour, raw material rate) and get a personalized profit projection instead of relying on fixed assumptions.

---

## Author

**Soundarya G** — Data Analyst
[LinkedIn](https://linkedin.com/in/soundarya29) · soundaryafocus@gmail.com