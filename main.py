import requests
import urllib3
import pandas as pd
import matplotlib.pyplot as plt

urllib3.disable_warnings()

ticker = input("Тикер: ")
url = f"https://iss.moex.com/iss/history/engines/stock/markets/shares/boards/TQBR/securities/{ticker}.json"

rows = []
start = 0
while 1:
    data = requests.get(url, params={"from": "2026-01-01", "start": start}, verify=False).json()
    chunk = data["history"]["data"]
    if not chunk:
        break
    columns = data["history"]["columns"]
    rows += chunk
    start += len(chunk)

df = pd.DataFrame(rows, columns = columns)
df = df[["TRADEDATE", "CLOSE"]].dropna()

print("Дней данных:", len(df))
print("Средняя цена:", round(df["CLOSE"].mean(), 2))
print("Максимум:", df["CLOSE"].max())
print("Минимум:", df["CLOSE"].min())



df["TRADEDATE"] = pd.to_datetime(df["TRADEDATE"])
df["MA20"] = df["CLOSE"].rolling(20).mean()

plt.figure(figsize=(12, 6))
plt.plot(df["TRADEDATE"], df["CLOSE"], label="Цена")
plt.plot(df["TRADEDATE"], df["MA20"], label="Средняя за 20 дней")
plt.title(f"{ticker}: цена за 2026 год")
plt.legend()
plt.grid(True)
plt.show()

df.to_excel(f"{ticker}_report.xlsx", index=False)