import json
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="SOC Incident Response Dashboard",
    layout="wide"
)

st.title("🚨 SOC Incident Response Dashboard")

# Load data
with open("output/incident_report.json") as f:
    incident_reports = json.load(f)

with open("output/executive_report.json") as f:
    executive_reports = json.load(f)

# Sidebar selection
incident_ids = [i["incident_id"] for i in incident_reports]
selected_incident = st.sidebar.selectbox(
    "Select Incident",
    incident_ids
)

incident = next(
    i for i in incident_reports if i["incident_id"] == selected_incident
)
executive = next(
    e for e in executive_reports if e["Incident ID"] == selected_incident
)

# Top metrics
col1, col2, col3 = st.columns(3)
col1.metric("Severity", incident["severity"])
col2.metric("Incident Type", incident["alert_type"])
col3.metric("Status", executive["Status"])

st.divider()

# Playbook Section
st.subheader("📘 Response Playbook")
st.info(incident["playbook"])

# Actions Section
st.subheader("✅ Executed Response Actions")
for action in incident["executed_actions"]:
    st.success(action)

st.divider()

# Timeline Section
st.subheader("⏱️ Incident Timeline")
timeline_df = pd.DataFrame(incident["timeline"])
st.dataframe(timeline_df, use_container_width=True)

st.divider()

# Executive Summary
st.subheader("📄 Executive Summary")
st.write(executive["Summary"])

st.subheader("🔁 Follow-Up Recommendations")
for rec in executive["Follow-Up Recommendations"]:
    st.warning(rec)

