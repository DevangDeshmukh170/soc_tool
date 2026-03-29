import sys
sys.path.append('.')
import os
from dotenv import load_dotenv
load_dotenv()
from app.main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)