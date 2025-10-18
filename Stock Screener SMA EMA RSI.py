#!/usr/bin/env python
# coding: utf-8

# In[25]:


import pandas as pd
import matplotlib.pyplot as plt


# In[26]:


df=pd.read_csv("Quote-Equity-RELIANCE-EQ-05-09-2025-to-05-10-2025.csv")


# In[27]:


df['Date ']=pd.to_datetime(df['Date '])


# In[28]:


df.columns=df.columns.str.strip()


# In[74]:


df.head()


# In[32]:


df['close'] = df['close'].astype(str).str.replace(',', '').str.strip()


# In[35]:


df['close']=pd.to_numeric(df['close'])


# In[40]:


df['Daily Return']=df['close'].pct_change()


# In[42]:


df['Daily Return']=(df['Daily Return']*100).round(2).astype(str)+'%'


# In[45]:


df.head()


# In[50]:


df['SMA_20']=df['close'].rolling(window=10).mean()


# In[52]:


df['EMA_20']=df['close'].ewm(span=20,adjust=False).mean()


# In[53]:


df


# In[56]:


plt.figure(figsize=(14,6))
plt.plot(df['Date'],df['close'],label='Close Price')
plt.plot(df['Date'],df['SMA_20'],label='20 Day SMA')
plt.plot(df['Date'],df['EMA_20'],label='20 Day EMA',linestyle='--')
plt.legend()
plt.xlabel('Date')
plt.ylabel('Price')
plt.title('Reliance stock prices with SMA and EMA')
plt.show()


# # Stock Screener with SMA, EMA & RSI

# In[2]:


get_ipython().system('pip install yfinance')


# In[3]:


import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt


# In[4]:


stocks = ['TCS.NS', 'INFY.NS', 'RELIANCE.NS', 'HDFCBANK.NS', 'ITC.NS','BRITANNIA.NS','AXISBANK.NS','COALINDIA.NS']


# In[5]:


data=yf.download(stocks, start='2024-04-01',end='2025-10-01')['Close']
data.tail()


# In[6]:


def calculate_rsi(series,period=14):
    delta = series.diff()
    
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

   
    avg_gain = gain.ewm(alpha=1/period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/period, min_periods=period, adjust=False).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return rsi


# In[7]:


results=[]

for stock in stocks:
    df=pd.DataFrame(data[stock])
    df.rename(columns={df.columns[0]:'Close'},inplace=True)
    df['SMA_20']=df['Close'].rolling(window=20).mean()
    df['EMA_50']=df['Close'].ewm(span=50,adjust=False).mean()
    df['RSI']=calculate_rsi(df['Close'])
    
    latest=df.iloc[-1]
    signal='HOLD'
    
    if latest['SMA_20']>latest['EMA_50'] and latest['RSI']<30:
        signal='BUY'
    elif latest['SMA_20']<latest['EMA_50'] and latest['RSI']>70:
        signal ='SELL'
        
    results.append({
        'Stock': stock.replace('.NS',''),
        'Close': round(latest['Close'],2),
        'SMA_20': round(latest['SMA_20'],2),
        'EMA_50': round(latest['EMA_50'],2),
        'RSI': round(latest['RSI'],2),
        'Signal':signal
    })


# In[8]:


screener=pd.DataFrame(results)
screener


# In[10]:


screener.to_excel(r"C:\Users\tr21\Documents\output.xlsx", index=False)


# In[67]:


stock_to_plot = 'TCS.NS'
df_plot = pd.DataFrame(data[stock_to_plot])
df_plot.rename(columns={stock_to_plot: 'Close'}, inplace=True)
df_plot['SMA_20'] = df_plot['Close'].rolling(20).mean()
df_plot['EMA_50'] = df_plot['Close'].ewm(span=50, adjust=False).mean()

plt.figure(figsize=(14,8))
plt.plot(df_plot['Close'], label='Close', linewidth=2)
plt.plot(df_plot['SMA_20'], label='SMA 20', linestyle='--')
plt.plot(df_plot['EMA_50'], label='EMA 50', linestyle='-.')
plt.title(f"{stock_to_plot} - Price, SMA & EMA")
plt.xlabel("Date")
plt.ylabel("Price (₹)")
plt.legend()
plt.grid(True)
plt.show()


# In[73]:


plt.figure(figsize=(12,6))
plt.plot(df['RSI'],color='purple',label='RSI (14)')
plt.axhline(70, color='red', linestyle='--', linewidth=1)
plt.axhline(30, color='green', linestyle='--', linewidth=1)
plt.fill_between(df_plot.index, 70, 100, color='red', alpha=0.1)    
plt.fill_between(df_plot.index, 0, 30, color='green', alpha=0.1)
plt.title("Relative Strength Index (RSI) (TCS.NS)")
plt.xlabel("Date")
plt.ylabel("RSI")
plt.legend()
plt.grid(True)
plt.show()


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




