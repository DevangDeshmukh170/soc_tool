def tag_ioc(ioc):
    """Automatically tag IOCs based on title content"""
    tags = []
    title_lower = ioc["title"].lower()
    
    if "malware" in title_lower:
        tags.append("malware")
    if "phishing" in title_lower:
        tags.append("phishing")
    if "c2" in title_lower or "command" in title_lower:
        tags.append("c2")
    
    ioc["tags"] = tags
    return ioc