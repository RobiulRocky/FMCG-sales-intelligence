"""Streamlit dashboard for the synthetic Bangladesh FMCG sales case study."""
from pathlib import Path
import runpy
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'/'fmcg_sales.csv'
st.set_page_config(page_title='FMCG Sales Intelligence',page_icon='📊',layout='wide')
st.title('FMCG Sales Intelligence Dashboard')
st.caption('Bangladesh market case study • Synthetic demonstration data • BDT')
if not DATA.exists():
    st.info('Generating the reproducible sample dataset...')
    runpy.run_path(str(ROOT/'src'/'generate_data.py'))
df=pd.read_csv(DATA,parse_dates=['date'])
with st.sidebar:
    st.header('Filters')
    regions=st.multiselect('Region',sorted(df.region.unique()),default=sorted(df.region.unique()))
    categories=st.multiselect('Category',sorted(df.category.unique()),default=sorted(df.category.unique()))
    channels=st.multiselect('Channel',sorted(df.channel.unique()),default=sorted(df.channel.unique()))
    start,end=st.date_input('Date range',(df.date.min().date(),df.date.max().date()))
f=df[df.region.isin(regions)&df.category.isin(categories)&df.channel.isin(channels)&df.date.between(pd.Timestamp(start),pd.Timestamp(end))]
if f.empty: st.warning('No records match the selected filters.'); st.stop()
rev=f.revenue_bdt.sum(); gp=f.gross_profit_bdt.sum(); units=f.units_sold.sum(); margin=gp/rev if rev else 0
c1,c2,c3,c4=st.columns(4)
c1.metric('Revenue',f'৳{rev:,.0f}'); c2.metric('Units sold',f'{units:,.0f}'); c3.metric('Gross profit',f'৳{gp:,.0f}'); c4.metric('Gross margin',f'{margin:.1%}')
monthly=f.assign(month=f.date.dt.to_period('M').astype(str)).groupby('month',as_index=False).agg(revenue_bdt=('revenue_bdt','sum'),gross_profit_bdt=('gross_profit_bdt','sum'))
left,right=st.columns(2)
left.subheader('Monthly revenue trend'); left.plotly_chart(px.line(monthly,x='month',y='revenue_bdt',markers=True,labels={'month':'Month','revenue_bdt':'Revenue (BDT)'}),use_container_width=True)
region=f.groupby('region',as_index=False).revenue_bdt.sum().sort_values('revenue_bdt',ascending=False)
right.subheader('Revenue by region'); right.plotly_chart(px.bar(region,x='region',y='revenue_bdt',labels={'region':'Region','revenue_bdt':'Revenue (BDT)'}),use_container_width=True)
left,right=st.columns(2)
cat=f.groupby('category',as_index=False).revenue_bdt.sum().sort_values('revenue_bdt',ascending=False)
left.subheader('Category contribution'); left.plotly_chart(px.pie(cat,names='category',values='revenue_bdt',hole=.45),use_container_width=True)
prod=f.groupby('product',as_index=False).agg(revenue_bdt=('revenue_bdt','sum'),units_sold=('units_sold','sum'),gross_profit_bdt=('gross_profit_bdt','sum')).sort_values('revenue_bdt',ascending=False)
right.subheader('Top products'); right.dataframe(prod.head(10),hide_index=True,use_container_width=True)
st.subheader('Channel performance')
channel=f.groupby('channel',as_index=False).agg(revenue_bdt=('revenue_bdt','sum'),units_sold=('units_sold','sum'),gross_profit_bdt=('gross_profit_bdt','sum'))
st.dataframe(channel,hide_index=True,use_container_width=True)
st.download_button('Download filtered data (CSV)',f.to_csv(index=False).encode(),file_name='filtered_fmcg_sales.csv',mime='text/csv')
st.info('All records are simulated for portfolio demonstration. Do not present results as actual company performance.')
