# ☁️ Azure Outage & Cyber Incident: Loss & Recovery Analytics

An interactive, executive-level Data Analytics dashboard built with **Python, Pandas, NumPy, Plotly, and Streamlit** to quantify financial losses, SLA penalty exposure, and Mean Time to Recovery (MTTR) optimization across **1,200 simulated enterprise cloud incidents**.

🔗 **Live Dashboard:** https://azure-outage-loss-recovery-analytics-ucz9zozft5ch3japk2hnz8.streamlit.app 
💻 **GitHub Repository:** `https://github.com/asthadewangan82/Azure-Outage-Loss-Recovery-Analytics`

---

## 📌 Project Overview & Business Problem
When a major cloud outage or cyber incident occurs (such as a DDoS attack, kernel/agent crash, BGP routing failure, or storage cluster outage), enterprises don’t just face server downtime—they suffer **direct hourly revenue loss**, **daily revenue drops (%)**, and **SLA credit penalties**.

This dashboard answers 4 core business questions:
1. **Where & why are the biggest financial losses occurring?** (Breakdown by root cause, cloud region, and industry sector)
2. **How fast can systems recover?** (Tracking MTTD + MTTR across different failover architectures)
3. **What is the impact of upgrading failover architecture?** (Benchmarking *Multi-Region Active-Active* vs. *Automated Zone Redundancy* vs. *Manual Backup Restore*)
4. **How much time and money can be saved?** (Interactive *What-If* Recovery & Cost-Savings Simulator)

---

## 📊 Dashboard Tabs & Features
* **1. Financial Loss & % Impact:** Stacked bar chart of direct revenue loss vs. SLA penalties by root cause, plus a heatmap showing average daily revenue loss (%) across Azure services and industry sectors.
* **2. Recovery Speed (MTTR) & Architecture:** Box plots and scatter analysis comparing recovery duration and resilience scores across failover tiers with a summary benchmark table.
* **3. What-If Recovery Simulator:** Interactive sliders to adjust hourly revenue, outage duration, AI detection speedup (MTTD %), and auto-failover speedup (MTTR %) to calculate instant dollar and time savings.
* **4. Actionable Strategy & Data Explorer:** Data-backed engineering recommendations and an interactive table of filtered incident records.

---

## 🗂️ Repository Structure
```text
Azure-Outage-Loss-Recovery-Analytics/
├── app.py                        # Main Streamlit dashboard application
├── generate_azure_data.py        # Script to generate 1,200 simulated enterprise incidents
├── azure_outage_impact_data.csv  # Processed dataset (17 columns)
├── requirements.txt              # Python dependencies for Streamlit Cloud
└── README.md                     # Project documentation
