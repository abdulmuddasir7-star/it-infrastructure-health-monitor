import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="IT Infrastructure Health Monitor", layout="wide")
st.title("IT Infrastructure & Network Health Monitor")
st.caption("Real-time overview of gateways, switches, servers, latency, and SLA uptime")

nodes = pd.DataFrame({
    "Device": [
        "Core-Gateway-01",
        "Core-Switch-24P-A",
        "Access-Switch-24P-B",
        "File-NAS-Storage",
        "Auth-Identity-Srv",
        "Edge-AP-Floor1"
    ],
    "Role": [
        "Security Gateway",
        "Distribution Switch",
        "Access Switch",
        "Network Storage",
        "Directory & Auth",
        "Wireless AP"
    ],
    "CPU_%": [34, 22, 19, 48, 41, 27],
    "Memory_%": [52, 38, 35, 71, 64, 40],
    "Latency_ms": [2.1, 1.4, 1.8, 3.6, 2.9, 4.2],
    "Uptime_%": [99.98, 99.99, 99.95, 99.92, 99.96, 99.89]
})

nodes["Status"] = np.where(
    (nodes["CPU_%"] > 80) | (nodes["Memory_%"] > 85) | (nodes["Latency_ms"] > 20),
    "Warning",
    "Healthy"
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Monitored Nodes", len(nodes))
c2.metric("Healthy Nodes", int((nodes["Status"] == "Healthy").sum()))
c3.metric("Avg Latency", f"{nodes['Latency_ms'].mean():.1f} ms")
c4.metric("Avg Uptime", f"{nodes['Uptime_%'].mean():.2f}%")

status_filter = st.selectbox("Filter by Status", ["All", "Healthy", "Warning"])
filtered = nodes if status_filter == "All" else nodes[nodes["Status"] == status_filter]

st.subheader("CPU & Memory Utilization by Device (%)")
st.bar_chart(filtered.set_index("Device")[["CPU_%", "Memory_%"]])

st.subheader("Device Telemetry & SLA Table")
st.dataframe(filtered, use_container_width=True)
