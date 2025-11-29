import streamlit as st
import pandas as pd
import plotly.express as px
import yfinance as yf  # For US/India indices

# Load data
nifty = yf.download('^NSEI', start='2020-01-01')['Close']
sp500 = yf.download('^GSPC', start='2020-01-01')['Close']
df = pd.DataFrame({'Nifty': nifty, 'SP500': sp500}).dropna()
df['Correlation'] = df['Nifty'].rolling(30).corr(df['SP500'])  # 30-day rolling

# Dashboard
st.title('Indian Market: US Influence Dashboard')
fig = px.line(df, y=['Nifty', 'SP500'], title='Nifty vs S&P 500')
st.plotly_chart(fig)

# Add NSE API calls for live gainers (use requests to fetch JSON from stock-market-india endpoints)
