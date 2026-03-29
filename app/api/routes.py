from fastapi import APIRouter
from ..database.db import iocs_collection
from collections import Counter

router = APIRouter()

@router.get("/iocs")
def get_iocs():
    """Retrieve all IOCs"""
    return list(iocs_collection.find({}, {"_id": 0}))

@router.get("/iocs/stats")
def get_stats():
    """Retrieve statistics on IOCs by type and tags"""
    iocs = list(iocs_collection.find({}, {"type": 1, "tags": 1}))
    type_counts = Counter(ioc["type"] for ioc in iocs)
    tag_counts = Counter(tag for ioc in iocs for tag in ioc["tags"])
    return {"type_counts": dict(type_counts), "tag_counts": dict(tag_counts)}

@router.get("/iocs/{ioc_type}")
def get_iocs_by_type(ioc_type: str):
    """Retrieve IOCs filtered by type"""
    return list(iocs_collection.find({"type": ioc_type}, {"_id": 0}))