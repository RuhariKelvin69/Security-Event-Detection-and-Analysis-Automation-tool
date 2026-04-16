import requests

def check_ip(ip, api_key):
    url = "https://api.abuseipdb.com/api/v2/check"

    headers = {
        "Key": api_key,
        "Accept": "application/json"
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    try:
        response = requests.get(url, headers=headers, params=params)

        if response.status_code != 200:
            return {
                "error": f"AbuseIPDB API error: {response.status_code}",
                "details": response.text
            }

        data = response.json()

        if "data" not in data:
            return {
                "error": "Unexpected response format",
                "response": data
            }

        info = data["data"]

        return {
            "source": "AbuseIPDB",
            "abuse_score": info.get("abuseConfidenceScore", 0),
            "total_reports": info.get("totalReports", 0),
            "country": info.get("countryCode", "N/A")
        }

    except Exception as e:
        return {"error": str(e)}
    
