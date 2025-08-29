from fastapi import FastAPI
from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base


DB_USER = "DBADMIN"
DB_PASS = "Admin123"
DB_HOST = "e5fc9e20-1349-4500-9b42-772b2207f3b5.hana.trial-us10.hanacloud.ondemand.com"
DB_PORT = "443"
DB_SCHEMA = "INVTRISK"


conn_str = f'hana+hdbcli://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}'
engine = create_engine(conn_str, echo=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# --- Table Mapping ---
class StockStatus(Base):
    __tablename__ = "STOCK_STATUS_UI"
    __table_args__ = {"schema": DB_SCHEMA}

    PRODUCT_ID = Column(String(50), primary_key=True)
    LOCATION_ID = Column(String(50), primary_key=True)
    PROJECTED_STOCK = Column(Float)
    SAFETY_STOCK = Column(Float)
    OFFSET_STOCK = Column(Float)
    STOCK_ON_HAND = Column(Float)
    LOCATION_TYPE = Column(String(20))
    WEEK_NUM = Column(Integer)
    YEAR = Column(Integer)
    WEEK_END_DATE = Column(DateTime)
    QUARTER = Column(String(5))
    MONTH = Column(String(20))
    STOCK_CONDITION = Column(String(20))
    STOCK_STATUS_WARNING = Column(String(50))


app = FastAPI()

@app.get("/stocks")
def get_stocks():
    try:
        db = SessionLocal()
        rows = db.query(StockStatus).all()
        results = []
        for r in rows:
            results.append({
                "PRODUCT_ID": r.PRODUCT_ID,
                "LOCATION_ID": r.LOCATION_ID,
                "PROJECTED_STOCK": float(r.PROJECTED_STOCK) if r.PROJECTED_STOCK is not None else None,
                "SAFETY_STOCK": float(r.SAFETY_STOCK) if r.SAFETY_STOCK is not None else None,
                "OFFSET_STOCK": float(r.OFFSET_STOCK) if r.OFFSET_STOCK is not None else None,
                "STOCK_ON_HAND": float(r.STOCK_ON_HAND) if r.STOCK_ON_HAND is not None else None,
                "LOCATION_TYPE": r.LOCATION_TYPE,
                "WEEK_NUM": r.WEEK_NUM,
                "YEAR": r.YEAR,
                "WEEK_END_DATE": r.WEEK_END_DATE.strftime("%Y-%m-%d %H:%M:%S") if r.WEEK_END_DATE else None,
                "QUARTER": r.QUARTER,
                "MONTH": r.MONTH,
                "STOCK_CONDITION": r.STOCK_CONDITION,
                "STOCK_STATUS_WARNING": r.STOCK_STATUS_WARNING
            })
        return {"status_code": 200, "results": results}
    except Exception as e:
        return {"status_code": 500, "error": str(e)}
    finally:
        try:
            db.close()
        except:
            pass
