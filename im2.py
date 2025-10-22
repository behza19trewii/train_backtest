from backtesting import Backtest, Strategy
from backtesting.lib import crossover
import talib
import datetime as dt
import yfinance as yf


class MYmacdstrategy(Strategy):
    def init(self):
        price = self.data.Close
        self.macd = self.I(lambda x: talib.MACD(x)[0], price)
        self.macd_signal = self.I(lambda x: talib.MACD(x)[1], price)

    def next(self):
        if crossover(self.macd, self.macd_signal):
            self.buy()
        elif crossover(self.macd_signal, self.macd):
            self.sell()


# بازه زمانی
start = dt.datetime(2020, 1, 1)
finish = dt.datetime(2022, 1, 1)

# دانلود داده از یاهو فایننس
data = yf.download("TSLA", start=start, end=finish, group_by='ticker')

# # ✅ چون سطح اول 'Price' است و سطح دوم 'TSLA' → ما سطح دوم را می‌خواهیم
data.columns = data.columns.get_level_values(1)

# # ✅ حالا ستون‌ها دقیقاً این هستند:
# # ['Close', 'High', 'Low', 'Open', 'Volume']
data = data[['Open', 'High', 'Low', 'Close', 'Volume']]

# # بررسی ساختار نهایی
print("ستون‌های نهایی:", data.columns.tolist())
print(data.head())

# اجرای بک‌تست
backtest = Backtest(data, MYmacdstrategy, commission=.003, exclusive_orders=True)
print(backtest.run()) 
backtest.plot()
