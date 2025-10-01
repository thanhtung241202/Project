from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from StockUpdate import is_trading_time, queueStockUpdate, results_queue
import threading

app = FastAPI()

# Cho phép frontend gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
symbol = 'YEG'
@app.get("/api/data")
def get_data(symbol: str = "YEG"):
    if is_trading_time():
        q = queueStockUpdate(symbol)
        data = list(q.queue)
        labels = [t for t, _ in data]
        values = [p for _, p in data]
        return {"labels": labels, "values": values}
    else:
        return {"labels": [], "values": []}