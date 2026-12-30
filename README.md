# FMCG Sales Intelligence Dashboard — Bangladesh Case Study

An interactive Streamlit portfolio project demonstrating sales analytics and commercial reporting for a fictional FMCG business operating across Bangladesh.

**Data integrity:** All data is synthetic and generated for learning and portfolio demonstration. It is not actual company sales data and must not be presented as such.

## Dashboard features
- Revenue, units sold, gross profit, and gross margin KPI cards
- Filters for date, region, product category, and sales channel
- Monthly revenue trend
- Regional revenue comparison
- Category contribution
- Top-product and channel-performance tables
- Download filtered data as CSV

## Dataset
The app automatically generates `data/fmcg_sales.csv` on first launch using the reproducible script at `src/generate_data.py`. The generated dataset contains daily simulated sales records for 2025 across eight Bangladesh divisions, ten products, four categories, and three sales channels. Monetary values are in BDT.

Each row is a product-region-channel-day combination, not an individual customer order. Do not interpret row counts as actual order counts.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/generate_data.py  # optional; the app also generates it automatically
streamlit run app.py
```

## Reproduce summary analysis

```bash
python src/analyze.py
```

## CV project description
**FMCG Sales Intelligence Dashboard | Python, Pandas, Streamlit, Plotly**
- Built an interactive dashboard using a reproducible synthetic Bangladesh FMCG dataset.
- Analysed revenue, units, gross profit, product/category contribution, regional performance, and channel mix.
- Implemented interactive filters and CSV export for exploratory commercial analysis.
- Documented data assumptions and limitations to distinguish simulated results from actual business performance.

## License
MIT. See `LICENSE`.

## FMCG360 SaaS prototype
The `fmcg360/` directory contains the interactive browser prototype, product roadmap, API scaffold, and PostgreSQL migrations for the planned FMCG360 multi-tenant SaaS product.

- [Open the FMCG360 dashboard source](fmcg360/index.html)
- [FMCG360 setup and limitations](fmcg360/README.md)
- [API setup](fmcg360/backend/README.md)
- [Product roadmap](fmcg360/PRODUCT_ROADMAP.md)

The dashboard is a static preview. The API and database migrations are development scaffolding and are not connected to a live customer environment.