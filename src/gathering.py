import yfinance as yf

currency = yf.download(['BTC-USD','TRX-USD'], period='5d')

