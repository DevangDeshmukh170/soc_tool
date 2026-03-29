from ..collectors.otx import fetch_otx_pulses
from ..services.tagging import tag_ioc
from ..database.db import iocs_collection
import logging

logger = logging.getLogger(__name__)

def ingest_iocs():
    """Ingest IOCs from collectors, tag them, and store in database"""
    try:
        iocs = fetch_otx_pulses()
        logger.info(f"Fetched {len(iocs)} IOCs from OTX")
        
        for ioc in iocs:
            # Normalize type
            original_type = ioc["type"]
            if original_type in ["IPv4", "IPv6"]:
                ioc["type"] = "ip"
            elif original_type in ["domain", "hostname"]:
                ioc["type"] = "domain"
            elif original_type in ["URL", "URI"]:
                ioc["type"] = "url"
            elif original_type.startswith("FileHash"):
                ioc["type"] = "hash"
            else:
                logger.warning(f"Skipping unknown IOC type: {original_type}")
                continue
            
            # Tag the IOC
            ioc = tag_ioc(ioc)
            
            # Upsert into database
            iocs_collection.update_one(
                {"indicator": ioc["indicator"]},
                {"$set": ioc},
                upsert=True
            )
        
        logger.info("IOC ingestion completed successfully")
    except Exception as e:
        logger.error(f"Error during IOC ingestion: {e}")
        raise