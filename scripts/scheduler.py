import schedule
import time
import sys
sys.path.append('.')
import os
from dotenv import load_dotenv
load_dotenv()
from app.services.ingestion import ingest_iocs
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_scheduler():
    """Run the ingestion scheduler every 10 minutes"""
    logger.info("Starting IOC ingestion scheduler")
    schedule.every(10).minutes.do(ingest_iocs)
    
    # Run initial ingestion
    try:
        ingest_iocs()
    except Exception as e:
        logger.error(f"Initial ingestion failed: {e}")
    
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

if __name__ == "__main__":
    run_scheduler()