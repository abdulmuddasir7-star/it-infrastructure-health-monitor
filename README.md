# IT Infrastructure & Network Health Monitor

**Live Interactive App:** [Open Health Monitor](https://it-infrastructure-health-monitor-s6s4yej6gq6eq8wqsgcvad.streamlit.app/)

An interactive IT operations dashboard built with Python and Streamlit to track network devices, server resource utilization, latency, and uptime SLAs.

## Key Features
* **Fleet & SLA Summary:** Monitors 6 infrastructure nodes, tracking healthy node count, average latency (`2.7 ms`), and SLA uptime (`99.95%`).
* **Resource & Status Filtering:** Filters devices by health status and visualizes CPU and memory utilization across gateways, switches, servers, and access points.
* **Structured Telemetry View:** Displays per-device latency, memory, and uptime metrics in an interactive table.

## Tech Stack
* **Python** (Pandas, NumPy)
* **Streamlit** (Interactive Operations UI)

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
