import requests
import os
from datetime import datetime

def fetch_otx_pulses():
    """Fetch subscribed pulses from AlienVault OTX API"""
    api_key = os.getenv("OTX_API_KEY")
    if not api_key:
        raise ValueError("OTX_API_KEY not set")
    
    url = "https://otx.alienvault.com/api/v1/pulses/subscribed"
    headers = {"X-OTX-API-KEY": api_key}
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        pulses = response.json()["results"]
        
        iocs = []
        for pulse in pulses:
            title = pulse.get("name", "")
            created = pulse.get("created", "")
            
            for indicator in pulse.get("indicators", []):
                ioc = {
                    "type": indicator.get("type", ""),
                    "indicator": indicator.get("indicator", ""),
                    "source": "OTX",
                    "title": title,
                    "created": created,
                    "tags": []  # To be filled by tagging service
                }
                iocs.append(ioc)
        
        return iocs
    except requests.RequestException as e:
        raise Exception(f"Failed to fetch OTX pulses: {e}")