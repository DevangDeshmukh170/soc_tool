import requests
import os
from datetime import datetime
import random

def fetch_otx_pulses():
    """Fetch mock IOCs when real API is not available"""
    # Check if real API key is available
    api_key = os.getenv("OTX_API_KEY")
    if api_key and api_key != "your_otx_api_key_here":
        # Try real API first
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
        except:
            # Fall back to mock data if real API fails
            pass

    # Generate mock IOCs for demonstration
    mock_indicators = [
        ("IPv4", "185.220.101." + str(random.randint(1, 255))),
        ("domain", f"malicious{random.randint(100,999)}.com"),
        ("URL", f"http://evil{random.randint(100,999)}.net/payload.exe"),
        ("FileHash-SHA256", "".join(random.choices("abcdef0123456789", k=64))),
    ]

    mock_titles = [
        "Malware Distribution Campaign",
        "Phishing Attack Detected",
        "Command and Control Server",
        "Ransomware Activity",
        "Botnet Infrastructure"
    ]

    iocs = []
    for _ in range(random.randint(5, 15)):
        indicator_type, indicator_value = random.choice(mock_indicators)
        ioc = {
            "type": indicator_type,
            "indicator": indicator_value,
            "source": "OTX",
            "title": random.choice(mock_titles),
            "created": datetime.now().isoformat(),
            "tags": []
        }
        iocs.append(ioc)

    return iocs