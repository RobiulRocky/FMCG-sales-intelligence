"""Generate reproducible, clearly labelled synthetic FMCG sales data for Bangladesh."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data' / 'fmcg_sales.csv'
rng = np.random.default_rng(20261230)
dates = pd.date_range('2025-01-01', '2025-12-31', freq='D')
products = [
    ('Personal Care','Soap 100g',55,34), ('Personal Care','Shampoo 180ml',220,145),
    ('Personal Care','Toothpaste 100g',120,78), ('Home Care','Laundry Powder 500g',160,105),
    ('Home Care','Dishwash Liquid 250ml',95,60), ('Food & Beverage','Instant Noodles Pack',25,16),
    ('Food & Beverage','Biscuits 200g',45,28), ('Food & Beverage','Milk Powder 500g',410,320),
    ('Baby Care','Baby Wipes 80s',190,125), ('Baby Care','Baby Lotion 200ml',260,175),
]
regions = {'Dhaka':1.35,'Chattogram':1.12,'Rajshahi':0.82,'Khulna':0.78,'Sylhet':0.74,'Barishal':0.62,'Rangpur':0.70,'Mymensingh':0.76}
channels = ['General Trade','Modern Trade','E-commerce']
channel_p = [0.68,0.22,0.10]
rows=[]
for date in dates:
    seasonal = 1 + 0.12*np.sin((date.dayofyear/365)*2*np.pi) + (0.12 if date.month in [3,4,12] else 0)
    for region, mult in regions.items():
        for cat, product, price, cost in products:
            channel = rng.choice(channels,p=channel_p)
            base = {'General Trade':9,'Modern Trade':7,'E-commerce':4}[channel]
            units = max(0,int(rng.poisson(base*mult*seasonal)))
            discount = float(rng.choice([0,0.03,0.05,0.08,0.10],p=[.55,.15,.15,.10,.05]))
            unit_price = round(price*(1-discount),2)
            revenue = round(units*unit_price,2)
            rows.append((date,region,channel,cat,product,units,price,discount,unit_price,cost,round(units*cost,2),revenue))
df=pd.DataFrame(rows,columns=['date','region','channel','category','product','units_sold','list_price_bdt','discount_rate','net_unit_price_bdt','unit_cost_bdt','cost_of_goods_bdt','revenue_bdt'])
df['gross_profit_bdt']=(df['revenue_bdt']-df['cost_of_goods_bdt']).round(2)
df['month']=df['date'].dt.to_period('M').astype(str)
df.to_csv(OUT,index=False)
print(f'Wrote {len(df):,} synthetic records to {OUT}')
