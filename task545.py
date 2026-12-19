stocks = {"AAPL": 612.78, "IBM": 205.55, "FB": 10.75,
          "MSFT": 45.25, "AMZN": 306.21}

min_id = min(stocks, key=stocks.get)
max_id = max(stocks, key=stocks.get)

print(stocks[min_id], min_id)
print(stocks[max_id], max_id)
