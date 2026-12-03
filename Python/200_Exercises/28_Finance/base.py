#Run "pip install yfinance" in a terminal

import yfinance as yf

stocklist = ["VOW3.DE", "TSLA", "AAPL", "META", "TM", "NVDA", "ANT", "AMZN", "SOFI", "MRVL"]
for i in range(0,10):
    stock = yf.Ticker(stocklist[i])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)

print()
ticker = int(input("What ticker symbol do you want to look up?(# between 0 and 9) "))

if ticker == 0:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 1:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 2:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 3:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 4:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 5:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 6:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 7:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 8:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
elif ticker == 9:
    stock = yf.Ticker(stocklist[ticker])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("Current Price:", current_price)
else:
    print("That was not a possible response!")
