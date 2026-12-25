import pandas as pd
import matplotlib.pyplot as plt
google=pd.read_csv("google_us_d.csv")
meta=pd.read_csv("meta_us_d.csv")
aapl=pd.read_csv("aapl_us_d.csv")
amzn=pd.read_csv("amzn_us_d.csv")
msft=pd.read_csv("msft_us_d.csv")
for df in [google,meta,aapl,amzn,msft] :
    df['Date']=pd.to_datetime(df['Date'])

start="2022-01-01"
end="2024-12-31"
google=[(google['Date']>=start)&(google['Date']<=end)]
meta=[(meta['Date']>=start)&(meta['Date']<=end)]
aapl=[(aapl['Date']>=start)&(aapl['Date']<=end)]
amzn=[(amzn['Date']>=start)&(amzn['Date']<=end)]
msft=[(msft['Date']>=start)&(msft['Date']<=end)]
def month_wise(df):
    df['Month']=df['Date'].dt.to_period('M')
    return df.groupby("Month")['Close'].mean()
google_m=month_wise(google)
meta_m=month_wise(meta)
aapl_m=month_wise(aapl)
amzn_m=month_wise(amzn)
msft_m=month_wise(msft)

plt.figure(figsize=(12,6))
plt.plot(google_m.index.astype(str),google_m.values,label="GOOGLE")
plt.plot(meta_m.index.astype(str),google_m.values,label="META")
plt.plot(aapl_m.index.astype(str),google_m.values,label="APPLE")
plt.plot(amzn_m.index.astype(str),google_m.values,label="AMZON")
plt.plot(msft_m.index.astype(str),google_m.values,label="MSFT")
plt.title("Month-Wise Average Closing Price(2023-2024)")
plt.xlabel("Month")
plt.ylabel("closing Price")
plt.xticks(rotation=45)
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()

