import yfinance as yf
import datetime as dt

start=dt.datetime(2020,1,1)
finish=dt.datetime(2022,1,1)
data=yf.download("TSLA",start=start,end=finish)

print(data.head(100))

data.to_csv("yahoo.csv")