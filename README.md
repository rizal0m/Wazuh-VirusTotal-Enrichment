# Wazuh + VirusTotal Alert Enrichment Automation
A simple Python-based automation project that enriches Wazuh security alerts using the VirusTotal API.  
This project demonstrates how SOC Analysts can automate IOC enrichment during alert triage.

---

## 📌 Project Overview
When Wazuh generates alerts containing IP addresses, file hashes, or URLs, a SOC Analyst normally checks each IOC manually using online threat intelligence tools.

This project automates that process.

The script:
- Reads a Wazuh-style alert (sample provided)
- Extracts IOCs (IP, URL, hash)
- Queries VirusTotal automatically
- Returns whether each IOC is:
  - malicious
  - suspicious
  - harmless

This helps reduce triage time and improves SOC efficiency.

---

## 🧪 Sample Alert File
The project includes a file:  
sample_alert.json

It imitates a Wazuh alert containing:
- Suspicious IP  
- Suspicious URL  
- Malicious hash  

This allows the project to run without needing a full Wazuh setup.

---

## 🚀 Features
- Automated IOC enrichment  
- VirusTotal API integration  
- Supports IPs, URLs, and file hashes  
- Beginner-friendly  
- Works even without Wazuh installed  

---

## 🛠 Installation

### 1. Clone the repository:https://github.com/rizal0m/Wazuh-VirusTotal-Enrichment.git
### 2. Install dependencies:pip install -r requirements.txt
### 3. Add your VirusTotal API key  
Open *main.py* and replace:
API_KEY = "PUT_YOUR_API_KEY_HERE"
---

## ▶ Running the Script
Run the script with: python main.py

You will see VirusTotal results for:
- IP address  
- URL  
- File hash  

Example output:

=== Wazuh Alert Enrichment ===

Checking IP: 45.155.205.121 {'malicious': 5, 'suspicious': 1, 'harmless': 10}

Checking URL: malicious-example.com {'malicious': 2, 'suspicious': 0, 'harmless': 75}

Checking File Hash: 44d88612fea8a8f36de82e1278abb02f {'malicious': 54, 'suspicious': 0, 'harmless': 1}

---
## 📂 Project Structure

Wazuh-VirusTotal-Enrichment/ │ ├── main.py ├── sample_alert.json ├── requirements.txt └── README.md

---

## 🎯 Skills Demonstrated
This project showcases key SOC skills:

- Python automation  
- Threat intelligence lookup  
- IOC enrichment process  
- Understanding Wazuh alerts  
- Real SOC workflow simulation  
- JSON log analysis  
- API integration  

Perfect for:
- SOC Analyst Resume  
- LinkedIn Projects  
- GitHub Portfolio  
- Interview Demonstration  

---

## 📘 Future Enhancements
- Add logging  
- Support multiple alerts  
- Export enriched results into CSV  
- Integrate with real Wazuh REST API  

---

## 🧑‍💻 Author
*Muhammed Risal (SOC Analyst)*  
GitHub:https://github.com/rizal0m