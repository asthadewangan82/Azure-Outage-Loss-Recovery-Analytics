import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Azure Outage & Cyber Loss Recovery Analytics",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {font-size: 2.2rem; font-weight: 700; color: #0F172A; margin-bottom: 0.2rem;}
    .sub-header {font-size: 1.05rem; color: #475569; margin-bottom: 1.5rem;}
    .insight-box {
        background-color: #F8FAFC;
        border-left: 5px solid #2563EB;
        padding: 1rem 1.2rem;
        border-radius: 6px;
        margin: 0.8rem 0;
        color: #1E293B;
    }
    .recovery-box {
        background-color: #F0FDF4;
        border-left: 5px solid #16A34A;
        padding: 1rem 1.2rem;
        border-radius: 6px;
        margin: 0.8rem 0;
        color: #14532D;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("azure_outage_impact_data.csv")

df = load_data()

st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/f/fa/Microsoft_Azure.svg", width=65)
st.sidebar.title("Incident Control Panel")
st.sidebar.markdown("Filter enterprise cloud incidents by region, sector, and root cause:")

selected_regions = st.sidebar.multiselect("Cloud Region", options=df['Region'].unique(), default=df['Region'].unique())
selected_sectors = st.sidebar.multiselect("Industry Sector", options=df['Industry_Sector'].unique(), default=df['Industry_Sector'].unique())
selected_causes = st.sidebar.multiselect("Incident Root Cause", options=df['Root_Cause'].unique(), default=df['Root_Cause'].unique())

filtered_df = df[
    (df['Region'].isin(selected_regions)) &
    (df['Industry_Sector'].isin(selected_sectors)) &
    (df['Root_Cause'].isin(selected_causes))
]

if filtered_df.empty:
    st.warning("No records match your current filter selection. Please select at least one option in each sidebar filter.")
    st.stop()

st.markdown('<div class="main-header">☁️ Azure Outage & Cyber Incident: Loss & Recovery Analytics</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">End-to-end financial impact assessment, SLA breach exposure, and Mean Time to Recovery (MTTR) optimization across global cloud workloads.</div>', unsafe_allow_html=True)

total_loss_m = filtered_df['Total_Financial_Loss_USD'].sum() / 1e6
avg_loss_pct = filtered_df['Daily_Revenue_Loss_Pct'].mean()
avg_mttr = filtered_df['MTTR_Mins'].mean()
sla_breach_rate = (filtered_df['SLA_Status'] != 'Within SLA (No Penalty)').mean() * 100
avg_rec_score = filtered_df['Recovery_Score'].mean()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Financial Loss", f"${total_loss_m:,.2f}M", f"{len(filtered_df):,} Incidents")
k2.metric("Avg Daily Revenue Loss", f"{avg_loss_pct:.1f}%", "Per Outage Event", delta_color="inverse")
k3.metric("Avg Recovery Time (MTTR)", f"{avg_mttr:.0f} mins", f"MTTD: {filtered_df['MTTD_Mins'].mean():.0f} mins")
k4.metric("SLA Breach Rate", f"{sla_breach_rate:.1f}%", "99.9% Uptime Missed", delta_color="inverse")
k5.metric("Recovery Efficiency", f"{avg_rec_score:.1f} / 100", "Resilience Index")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs([
    "📉 1. Financial Loss & % Impact",
    "⚡ 2. Recovery Speed (MTTR) & Architecture",
    "🎛️ 3. What-If Recovery Simulator",
    "📋 4. Actionable Strategy & Data Explorer"
])

with tab1:
    st.subheader("Where & Why Are the Biggest Financial Losses Occurring?")
    st.markdown("This section breaks down **direct operational revenue loss**, **SLA credit penalties**, and the **percentage of daily revenue wiped out** during cloud outages and cyber attacks.")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Total Financial Loss by Root Cause ($ Millions)")
        cause_loss = filtered_df.groupby('Root_Cause')[['Direct_Loss_USD', 'SLA_Penalty_USD']].sum().reset_index()
        cause_loss['Direct_Loss_M'] = cause_loss['Direct_Loss_USD'] / 1e6
        cause_loss['SLA_Penalty_M'] = cause_loss['SLA_Penalty_USD'] / 1e6
        cause_loss = cause_loss.sort_values('Direct_Loss_M', ascending=True)

        fig_cause = go.Figure()
        fig_cause.add_trace(go.Bar(y=cause_loss['Root_Cause'], x=cause_loss['Direct_Loss_M'], name='Direct Revenue Loss ($M)', orientation='h', marker_color='#2563EB'))
        fig_cause.add_trace(go.Bar(y=cause_loss['Root_Cause'], x=cause_loss['SLA_Penalty_M'], name='SLA Penalty Credits ($M)', orientation='h', marker_color='#F59E0B'))
        fig_cause.update_layout(barmode='stack', xaxis_title="Financial Impact ($ Millions)", yaxis_title="", height=400, legend=dict(orientation="h", y=1.12))
        st.plotly_chart(fig_cause, width='stretch')

    with c2:
        st.markdown("#### Daily Revenue Loss (%) by Industry Sector & Service")
        heat_df = filtered_df.groupby(['Industry_Sector', 'Azure_Service'])['Daily_Revenue_Loss_Pct'].mean().reset_index()
        heat_pivot = heat_df.pivot(index='Industry_Sector', columns='Azure_Service', values='Daily_Revenue_Loss_Pct')
        fig_heat = px.imshow(
            heat_pivot, text_auto='.1f', color_continuous_scale='Reds',
            labels=dict(x="Azure Service", y="Industry Sector", color="Avg Loss %")
        )
        fig_heat.update_layout(height=400)
        st.plotly_chart(fig_heat, width='stretch')

    top_cause = filtered_df.groupby('Root_Cause')['Total_Financial_Loss_USD'].sum().idxmax()
    top_sector = filtered_df.groupby('Industry_Sector')['Daily_Revenue_Loss_Pct'].mean().idxmax()
    st.markdown(f"""
    <div class="insight-box">
        <b>Key Financial Takeaway:</b> <b>{top_cause}</b> is the single largest driver of cumulative dollar losses, while <b>{top_sector}</b> suffers the highest percentage drop in daily revenue per incident due to real-time transaction dependency.
    </div>
    """, unsafe_allow_html=True)

with tab2:
    st.subheader("How Fast Can Systems Recover? (MTTR & Failover Architecture)")
    st.markdown("Downtime consists of **MTTD (Mean Time to Detect)** + **MTTR (Mean Time to Recover)**. Upgrading failover architecture dramatically cuts recovery duration and prevents SLA breaches.")

    r1, r2 = st.columns(2)
    with r1:
        st.markdown("#### Recovery Time (MTTR) by Failover Architecture")
        fig_box = px.box(
            filtered_df, x='Failover_Architecture', y='MTTR_Mins', color='Failover_Architecture',
            color_discrete_map={
                'Multi-Region Active-Active': '#10B981',
                'Automated Zone Redundancy': '#3B82F6',
                'Manual Backup Restore': '#EF4444'
            },
            labels={'MTTR_Mins': 'Recovery Time (Minutes)', 'Failover_Architecture': 'Architecture Tier'}
        )
        fig_box.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig_box, width='stretch')

    with r2:
        st.markdown("#### Downtime vs. Financial Loss (% Daily Revenue)")
        sample_scatter = filtered_df.sample(min(400, len(filtered_df)), random_state=42)
        fig_scat = px.scatter(
            sample_scatter, x='Total_Downtime_Mins', y='Daily_Revenue_Loss_Pct',
            color='Failover_Architecture', size='Total_Financial_Loss_USD',
            hover_data=['Incident_ID', 'Industry_Sector', 'Root_Cause'],
            color_discrete_map={
                'Multi-Region Active-Active': '#10B981',
                'Automated Zone Redundancy': '#3B82F6',
                'Manual Backup Restore': '#EF4444'
            },
            labels={'Total_Downtime_Mins': 'Total Outage Duration (Mins)', 'Daily_Revenue_Loss_Pct': 'Daily Revenue Lost (%)'}
        )
        fig_scat.update_layout(height=400)
        st.plotly_chart(fig_scat, width='stretch')

    arch_summary = filtered_df.groupby('Failover_Architecture').agg(
        Avg_MTTR_Mins=('MTTR_Mins', 'mean'),
        Avg_Loss_USD=('Total_Financial_Loss_USD', 'mean'),
        Avg_Loss_Pct=('Daily_Revenue_Loss_Pct', 'mean'),
        Recovery_Score=('Recovery_Score', 'mean')
    ).round(1).reset_index()
    st.markdown("#### Architecture Recovery Benchmark Table")
    st.dataframe(arch_summary, width='stretch', hide_index=True)

with tab3:
    st.subheader("Interactive Recovery Optimization & Cost-Savings Simulator")
    st.markdown("Adjust the sliders below to simulate how **faster threat detection (AI Monitoring)** and **automated multi-region failover** reduce outage losses for an enterprise.")

    s1, s2 = st.columns([1, 1.3])
    with s1:
        sim_hourly_rev = st.slider("Enterprise Hourly Revenue ($ USD)", 10000, 250000, 85000, step=5000)
        sim_current_downtime = st.slider("Current Unoptimized Outage Duration (Minutes)", 30, 480, 180, step=15)
        mttd_reduction = st.slider("AI Automated Alerting: Reduce Detection Time by (%)", 0, 80, 50, step=10)
        mttr_reduction = st.slider("Multi-Region Auto-Failover: Reduce Recovery Time by (%)", 0, 85, 65, step=5)

    with s2:
        daily_rev_sim = sim_hourly_rev * 24
        orig_direct = (sim_current_downtime / 60.0) * sim_hourly_rev
        orig_penalty = daily_rev_sim * (0.08 if sim_current_downtime > 180 else (0.03 if sim_current_downtime > 45 else 0.0))
        orig_total = orig_direct + orig_penalty
        orig_pct = (orig_total / daily_rev_sim) * 100

        opt_mttd = (sim_current_downtime * 0.15) * (1 - mttd_reduction / 100.0)
        opt_mttr = (sim_current_downtime * 0.85) * (1 - mttr_reduction / 100.0)
        new_downtime = max(5, opt_mttd + opt_mttr)

        new_direct = (new_downtime / 60.0) * sim_hourly_rev