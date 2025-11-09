from fastapi import *
from database import *
from models import *
from sqlalchemy.orm import *
app = FastAPI(title = "crud application using fastapi and sqlalchemy")

@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)
    
@app.get("/")
def read_root():
    return {"Message": "Your app is running"}

def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        print("Database session error:", e)
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)