import yfinance as yf
from sqlalchemy.orm import Session
from shared.database import SessionLocal
from shared import db_rows
import pandas as pd

def init_stocks():
    print("[] Initializing stocks...")
    db : Session = SessionLocal()
    try:
        __add_stocks(db)

    except Exception as e:
        db.rollback()
        print(f"    Error fetching market data: {e}")

    finally:
        db.close()

def __add_stocks(db: Session):
    stocks_to_add = [
        ('GC=F', 'Gold'),
        ('SI=F', 'Silver'),
        ('HG=F', 'Copper'),
        ('PL=F', 'Platinum'),
        ('CL=F', 'WTI Crude Oil'),
        ('BZ=F', 'Brent Crude'),
        ('NG=F', 'Natural Gas'),
        ('ZW=F', 'Wheat'),
        ('ZC=F', 'Corn'),
        ('ZS=F', 'Soybeans'),
        ('AUDUSD=X', 'AUD/USD'),
        ('EURGBP=X', 'EUR/GBP'),
        ('EURJPY=X', 'EUR/JPY'),
        ('EURUSD=X', 'EUR/USD'),
        ('GBPJPY=X', 'GBP/JPY'),
        ('GBPUSD=X', 'GBP/USD'),
        ('USDCAD=X', 'USD/CAD'),
        ('USDJPY=X', 'USD/JPY'),
        ('CDR.WA', 'CD Projekt'),
        ('PKN.WA', 'ORLEN'),
        ('PKO.WA', 'PKO Bank Polski'),
        ('KGH.WA', 'KGHM Polska Miedź'),
        ('PZU.WA', 'PZU'),

        ('AAPL', 'Apple Inc.'),
        ('MSFT', 'Microsoft Corporation'),
        ('NVDA', 'NVIDIA Corporation'),
        ('AMZN', 'Amazon.com Inc.'),
        ('TSLA', 'Tesla Inc.'),

        ('SPY', 'SPDR S&P 500 ETF Trust')
    ]
        
        
    for sta in stocks_to_add:
        exist = db.query(db_rows.StockRow).filter(db_rows.StockRow.ticker == sta[0]).first()
        if exist:
            continue
        db_stock = db_rows.StockRow(
            ticker = sta[0],
            name = sta[1]
        )
        db.add(db_stock)
        print(f"    Added stock {sta[0]} - {sta[1]}")
    db.commit()