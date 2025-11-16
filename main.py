import requests
import json

API_KEY = "af51af56fff088ddf73815534c9a09fd6aacdc7aa03e5247979acb5aab14e157"

def vt_lookup(value, type):
    url = f"https://www.virustotal.com/api/v3/{type}/{value}"
    headers = {"x-apikey": API_KEY}
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        result = response.json()
        
        try:
            malicious = result["data"]["attributes"]["last_analysis_stats"]["malicious"]
            suspicious = result["data"]["attributes"]["last_analysis_stats"]["suspicious"]
            harmless = result["data"]["attributes"]["last_analysis_stats"]["harmless"]
            
            return {
                "malicious": malicious,
                "suspicious": suspicious,
                "harmless": harmless
            }
        except:
            return {"error": "No stats available"}
    else:
        return {"error": "Lookup failed"}

# Load sample alert
with open("sample_alert.json", "r") as f:
    alert = json.load(f)

print("=== Wazuh Alert Enrichment ===")

# Enrich IP
ip = alert["data"]["srcip"]
print(f"\nChecking IP: {ip}")
print(vt_lookup(ip, "ip_addresses"))

# Enrich URL
url = alert["data"]["url"]
print(f"\nChecking URL: {url}")
print(vt_lookup(url.replace("http://", "").replace("https://", ""), "urls"))

# Enrich Hash
file_hash = alert["data"]["hash"]
print(f"\nChecking File Hash: {file_hash}")
print(vt_lookup(file_hash, "files"))