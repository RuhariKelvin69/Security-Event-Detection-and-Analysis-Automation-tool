import requests

def check_ip(ip, api_key):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
    
    headers = {
        "x-apikey": api_key
    }

    try:
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            return {
                "error": f"VirusTotal API error: {response.status_code}",
                "details": response.text
            }

        data = response.json()

        # 🔍 Validate structure before accessing
        if "data" not in data:
            return {
                "error": "Unexpected response format",
                "response": data
            }

        attributes = data["data"].get("attributes", {})
        stats = attributes.get("last_analysis_stats", {})

        return {
            "source": "VirusTotal",
            "malicious": stats.get("malicious", 0),
            "suspicious": stats.get("suspicious", 0),
            "harmless": stats.get("harmless", 0)
        }

    except Exception as e:
        return {"error": str(e)}
    
