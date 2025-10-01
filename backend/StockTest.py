from vnstock import Listing, Quote, Company, Finance, Trading, Screener 
from datetime import datetime, date, timedelta
from vnstock import Vnstock
import threading



now = datetime.now()
# Định dạng theo DD/MM/YYYY HH:MM:SS
formatted_time = now.strftime("%d/%m/%Y %H:%M:%S")
vn = Vnstock()

def listing():
    listing = Listing()
    return listing


def stockFind(symbol):
    stock = vn.stock(symbol=symbol, source='VCI')
    return stock 
# theo từng lệnh click

def stockIntraday(stock):
    df = stock.quote.intraday(page_size=10_000, show_log=False)
    intradate_data = df.iloc[-1]
    if()
    return intradate_data

def name(symbol):
    list = listing()
    df = list.all_symbols()
    company = df[df['symbol'] == symbol]
    company_name = company.loc[:, 'organ_name'].iloc[0]
    return company_name

def stockMonth(symbol):
    stock = Vnstock().stock(symbol=symbol, source='TCBS')
    enddate = date.today()
    period = timedelta(days=30)
    startdate = enddate - period
    start_str = startdate.strftime("%Y-%m-%d")
    end_str = enddate.strftime("%Y-%m-%d")
    stockhistroy = stock.quote.history(start=start_str, end=end_str, interval='1D')
    return stockhistroy

def stockIntradayFilter(df):
    time = str(df['time'])
    price = float(df['price'])
    point = [time, price]
    return point

def stockUpdate(symbol):
    stock = stockFind(symbol)
    stockIntraday = stockIntraday(stock)
    return stockIntradayFilter(stockIntraday)

def stockTime(symbol):
    thoi_gian_cho = 3000
    timer = threading.Timer(thoi_gian_cho, stockUpdate(symbol))
    while(True):
        timer.start()
        return timer
        if()



#YEG
symbol = input('Nhập symbol vào: ')
#companyName = name(symbol)
stockIntraday = stockIntraday(stockFind(symbol))
print(stockIntraday)
#print(stockMonth(symbol))
#print(f'Cổ phiếu {symbol} thuộc công ty {companyName} có giá trị {stockIntraday} vào lúc {}')
#print(stockIntradayFilter(stockIntraday))
