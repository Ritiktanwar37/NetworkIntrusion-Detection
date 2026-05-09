<p align="center">
  <img src="assets/banner.png" alt="Phishing Network Sentinel Banner" width="100%">
</p>

<h1 align="center">🛡️ Phishing Network Sentinel</h1>

<p align="center">
  <strong>Advanced AI-Powered Threat Detection & Drift-Aware Network Defense</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white" alt="MLflow">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
</p>

---

## 📖 Overview

**Phishing Network Sentinel** is a state-of-the-art cybersecurity solution designed to detect and mitigate phishing attacks in real-time. Built on a modular, drift-aware architecture, it leverages high-performance Gradient Boosting (XGBoost) models to analyze network heuristics and URL patterns with exceptional precision.

The system features a dual-interface architecture:
1.  **FastAPI Backend**: A robust microservice layer for inference and model management.
2.  **Premium Streamlit Dashboard**: A high-end, glassmorphic UI for direct URL scanning and batch network data analysis.

---

## 🖼️ Dashboard Preview

<p align="center">
  <img src="assets/dashboard_malicious.png" alt="Malicious URL Detection" width="90%">
</p>
<p align="center">
  <em><strong>Figure 1:</strong> Detection of a malicious phishing URL with high AI confidence.</em>
</p>

<br>

<p align="center">
  <img src="assets/dashboard_safe.png" alt="Safe URL Detection" width="90%">
</p>
<p align="center">
  <em><strong>Figure 2:</strong> Identification of a legitimate, safe URL.</em>
</p>

---

## ✨ Key Features

-   🔍 **Real-time URL Scanning**: Instant heuristic analysis of suspected malicious links.
-   🗃️ **Batch CSV Analysis**: Process massive network feature datasets for enterprise-scale auditing.
-   📉 **Drift-Aware Monitoring**: Integrated MLflow tracking to monitor model performance and data drift.
-   🏗️ **Enterprise Architecture**: Decoupled backend/frontend service model with containerization support.
-   💎 **Premium UX**: Modern digital interface with real-time feedback and high-fidelity visualizations.

---

## 🏗️ System Architecture

```mermaid
graph TD
    User([User]) --> WebApp[Streamlit Dashboard]
    WebApp -->|HTTP POST| API[FastAPI Microservice]
    API -->|Load Model| ModelLoader[Model Loader]
    ModelLoader -->|Get Weights| MLflow[(MLflow Registry)]
    API -->|Process| InferenceEngine[XGBoost Engine]
    InferenceEngine -->|Predictions| API
    API -->|JSON Result| WebApp
    WebApp -->|Render| UI[Visual Results]
```

---

## 🚀 Getting Started

### 🐳 Run with Docker (Recommended)

Quickly spin up the entire ecosystem using Docker Compose:

```bash
docker-compose up --build
```

The Web UI will be available at [http://localhost:8501](http://localhost:8501).

### ⚙️ Local Setup

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/Saurabh14082003/Intrusion_detection.git
    cd Intrusion_detection
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r drift_aware_network_defense/requirements.txt
    ```

3.  **Start the Services**:
    The Streamlit app automatically manages the FastAPI backend. Just run:
    ```bash
    streamlit run drift_aware_network_defense/app/streamlit_app.py
    ```

---

## 📂 Project Structure

```text
├── drift_aware_network_defense
│   ├── app/                # Streamlit Frontend Dashboard
│   ├── src/
│   │   ├── api/            # FastAPI Microservice & Routes
│   │   ├── core/           # Shared Utilities (Logger, Exceptions)
│   │   ├── data/           # Data Transformation & Validation
│   │   ├── models/         # Model Training & Inference Logic
│   │   └── monitoring/     # MLflow & Drift Detection
│   ├── configs/            # Global Configuration Files
│   ├── tests/              # Comprehensive Test Suite
│   └── Dockerfile          # Container Specs
├── assets/                 # Brand Assets & Visuals
└── docker-compose.yaml      # Multi-container Orchestration
```

---

## 🛡️ Security & Performance

-   **Model**: Optimized XGBoost Classifier trained on 30+ network heuristics.
-   **Logging**: Centralized asynchronous logging for audit trails.
-   **Scalability**: Stateless API design allowing for horizontal scaling behind a load balancer.

---

<p align="center">
  Built with ❤️ for a Safer Web
</p>
Updated by Ritik Tanwar
