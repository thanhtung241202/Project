from datetime import datetime, time
from vnstock import Vnstock
import queue

results_queue = queue.Queue(maxsize=30)

def is_trading_time():
    now = datetime.now()
    weekday = now.weekday()
    if weekday >= 5:  # T7, CN
        return False

    # Các khung giờ
    morning_open   = time(9, 0)
    morning_close  = time(11, 30)
    afternoon_open = time(13, 0)
    afternoon_close= time(15, 0)

    current_time = now.time()

    return (
        (morning_open <= current_time <= morning_close) or
        (afternoon_open <= current_time <= afternoon_close)
    )

# --- 2. Tìm mã chứng khoán ---
def stockFind(symbol):
    vn = Vnstock()
    return vn.stock(symbol=symbol, source="VCI")

# --- 3. Lấy dữ liệu intraday ---
def stockIntraday(stock):
    if not is_trading_time():
        return None
    df = stock.quote.intraday(page_size=10_000, show_log=False)
    if df.empty:
        return None
    return df.iloc[-1]

# --- 4. Chuẩn hóa dữ liệu ---
def stockIntradayFilter(df_row):
    if df_row is None:
        return None
    time_str = str(df_row["time"])
    price = float(df_row["price"])
    return [time_str, price]

def stockUpdate(symbol):

    stock = stockFind(symbol)
    intraday_data = stockIntraday(stock)
    return stockIntradayFilter(intraday_data)

# --- 6. Queue update ---
def queueStockUpdate(symbol):

    point = stockUpdate(symbol)
    if point:
        if results_queue.qsize() >= 30:
            results_queue.get()  # bỏ điểm cũ nhất
        results_queue.put(point)
    return results_queue
