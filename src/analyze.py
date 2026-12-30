"""Create summary tables from the synthetic FMCG sales dataset."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data'/'fmcg_sales.csv',parse_dates=['date'])
summary={
 'total_revenue_bdt':df.revenue_bdt.sum(),
 'total_units_sold':int(df.units_sold.sum()),
 'gross_profit_bdt':df.gross_profit_bdt.sum(),
 'gross_margin_pct':100*df.gross_profit_bdt.sum()/df.revenue_bdt.sum() if df.revenue_bdt.sum() else 0,
 'orders_proxy_rows':len(df),
}
print('SYNTHETIC DATASET SUMMARY')
for k,v in summary.items(): print(f'{k}: {v:,.2f}' if isinstance(v,float) else f'{k}: {v:,}')
print('\nRevenue by region (BDT)')
print(df.groupby('region').revenue_bdt.sum().sort_values(ascending=False).round(0).to_string())
print('\nRevenue by category (BDT)')
print(df.groupby('category').revenue_bdt.sum().sort_values(ascending=False).round(0).to_string())
