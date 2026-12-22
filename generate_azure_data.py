import pandas as pd
import numpy as np

np.random.seed(42)
n_rows = 1200

regions = ['Central India (Pune)', 'South India (Chennai)', 'US East (Virginia)', 'West Europe (Netherlands)', 'Southeast Asia (Singapore)']
services = ['Azure Virtual Machines', 'Azure SQL Database', 'Microsoft Entra ID', 'Azure Kubernetes (AKS)', 'Azure App Service']
sectors = ['Banking & FinTech', 'Aviation & Logistics', 'Healthcare & Hospitals', 'E-Commerce & Retail', 'IT & SaaS Enterprises']
root_causes = ['DDoS / Cyber Attack', 'Kernel / Agent Update Crash', 'BGP Routing Failure', 'Storage Cluster Outage', 'DNS Resolution Failure']
failover_types = ['Multi-Region Active-Active', 'Automated Zone Redundancy', 'Manual Backup Restore']

sector_hourly_rev = {
    'Banking & FinTech': (45000, 180000),
    'Aviation & Logistics': (35000, 140000),
    'E-Commerce & Retail': (25000, 110000),
    'Healthcare & Hospitals': (18000, 75000),
    'IT & SaaS Enterprises': (15000, 65000)
}

cause_downtime = {
    'DDoS / Cyber Attack': (90, 360),
    'Kernel / Agent Update Crash': (120, 480),
    'Storage Cluster Outage': (60, 240),
    'BGP Routing Failure': (30, 150),
    'DNS Resolution Failure': (20, 110)
}

failover_speed_factor = {
    'Multi-Region Active-Active': 0.35,
    'Automated Zone Redundancy': 0.65,
    'Manual Backup Restore': 1.25
}

data = []
dates = pd.date_range(start='2025-01-01', end='2026-11-30', freq='6h')

for i in range(n_rows):
    inc_id = f"AZ-INC-{10000 + i}"
    timestamp = np.random.choice(dates)
    region = np.random.choice(regions, p=[0.24, 0.16, 0.28, 0.18, 0.14])
    service = np.random.choice(services)
    sector = np.random.choice(sectors)
    cause = np.random.choice(root_causes, p=[0.26, 0.24, 0.18, 0.17, 0.15])
    failover = np.random.choice(failover_types, p=[0.25, 0.45, 0.30])
    
    raw_down = np.random.randint(*cause_downtime[cause])
    mttd = np.random.randint(4, 28)
    mttr = max(10, int(raw_down * failover_speed_factor[failover] + np.random.randint(-5, 15)))
    total_downtime = mttd + mttr
    
    low_rev, high_rev = sector_hourly_rev[sector]
    hourly_rev = round(np.random.uniform(low_rev, high_rev), 2)
    daily_rev = hourly_rev * 24
    
    direct_loss = round((total_downtime / 60.0) * hourly_rev, 2)
    
    if total_downtime > 180:
        sla_breach = "Severe Breach (25% Credit)"
        sla_penalty = round(daily_rev * 0.08, 2)
    elif total_downtime > 45:
        sla_breach = "Moderate Breach (10% Credit)"
        sla_penalty = round(daily_rev * 0.03, 2)
    else:
        sla_breach = "Within SLA (No Penalty)"
        sla_penalty = 0.0
        
    total_loss = round(direct_loss + sla_penalty, 2)
    loss_pct = round(min(95.0, (total_loss / daily_rev) * 100), 2)
    rec_score = round(max(15.0, min(98.0, 100 - (mttr / 4.2) + (15 if failover == 'Multi-Region Active-Active' else 0))), 1)
    
    data.append([
        inc_id, pd.to_datetime(timestamp).strftime('%Y-%m-%d'), region, service, sector,
        cause, failover, mttd, mttr, total_downtime, hourly_rev,
        direct_loss, sla_penalty, total_loss, loss_pct, sla_breach, rec_score
    ])

cols = [
    'Incident_ID', 'Date', 'Region', 'Azure_Service', 'Industry_Sector',
    'Root_Cause', 'Failover_Architecture', 'MTTD_Mins', 'MTTR_Mins', 'Total_Downtime_Mins',
    'Hourly_Revenue_USD', 'Direct_Loss_USD', 'SLA_Penalty_USD', 'Total_Financial_Loss_USD',
    'Daily_Revenue_Loss_Pct', 'SLA_Status', 'Recovery_Score'
]

df = pd.DataFrame(data, columns=cols)
df.to_csv('azure_outage_impact_data.csv', index=False)
print("Success! 'azure_outage_impact_data.csv' generated.")
