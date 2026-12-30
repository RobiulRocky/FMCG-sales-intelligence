# FMCG Sales Intelligence Dashboard — Bangladesh Case Study

A portfolio project demonstrating sales analytics, commercial reporting, and dashboard development for a fictional FMCG business operating across Bangladesh.

> **Data integrity notice:** The included dataset is entirely synthetic and generated for learning and portfolio demonstration. It is not Unilever, Nestlé, Marico, PRAN-RFL, or any other company's internal or actual sales data. Do not describe its findings as real company results.

## Business questions
- How does revenue change month to month?
- Which regions and product categories contribute the most revenue?
- Which products lead in revenue, units, and gross profit?
- How do General Trade, Modern Trade, and E-commerce compare?
- What commercial actions could management test based on the observed patterns?

## Dashboard features
- KPI cards: revenue, units sold, gross profit, and gross margin
- Filters for date, region, category, and sales channel
- Monthly revenue trend
- Regional revenue comparison
- Category contribution
- Top-product table
- Channel performance table
- Downloadable filtered CSV

## Dataset
`data/fmcg_sales.csv` contains daily simulated sales records for 2025 across eight Bangladesh divisions, ten products, four product categories, and three sales channels. Monetary values are in Bangladeshi taka (BDT).

Important: each row is a product-region-channel-day combination, not an individual customer order. `orders_proxy_rows` should therefore not be interpreted as actual order count. The dataset does not include customer-level or retailer-level records.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/generate_data.py  # optional: regenerate the deterministic sample data
streamlit run app.py
```

## Reproduce summary analysis

```bash
python src/analyze.py
```

## Suggested business-report structure
1. Executive summary
2. Dataset scope and limitations
3. Revenue and volume trends
4. Regional and category performance
5. Product and channel performance
6. Business implications and testable recommendations
7. Risks, assumptions, and next data requirements

## CV description (use after reviewing and running the project)
**FMCG Sales Intelligence Dashboard | Python, Excel-ready CSV, Streamlit, Plotly**
- Built an interactive sales dashboard using a reproducible synthetic Bangladesh FMCG dataset.
- Analysed revenue, units, gross profit, product/category contribution, regional performance, and channel mix.
- Implemented interactive filters and CSV export to support exploratory commercial analysis.
- Documented data assumptions and limitations to distinguish simulated results from actual business performance.

## Next improvements
- Add a monthly target table to calculate target achievement and variance.
- Add retailer and outlet-level data to analyse numeric distribution and productivity.
- Add promotion-level data to estimate discount effectiveness.
- Validate insights against real, permissioned company data before making business claims.

## License
MIT. See `LICENSE`.
