"""
Configuration file for Healthcare Security System
"""
import os

# Database Configuration
DATABASE_PATH = "healthcare_security.db"

# AI Model Configuration
ISOLATION_FOREST_CONFIG = {
    "contamination": 0.1,
    "n_estimators": 100,
    "max_samples": "auto",
    "random_state": 42
}

LSTM_CONFIG = {
    "sequence_length": 10,
    "hidden_units": 64,
    "epochs": 50,
    "batch_size": 32,
    "learning_rate": 0.001
}

AUTOENCODER_CONFIG = {
    "encoding_dim": 16,
    "epochs": 50,
    "batch_size": 32,
    "learning_rate": 0.001,
    "threshold_percentile": 95
}

# Threat Intelligence Configuration
THREAT_INTEL_SOURCES = {
    "alienvault": {
        "enabled": True,
        "api_key": os.getenv("ALIENVAULT_API_KEY", "demo_key"),
        "url": "https://otx.alienvault.com/api/v1/indicators"
    },
    "abuseipdb": {
        "enabled": True,
        "api_key": os.getenv("ABUSEIPDB_API_KEY", "demo_key"),
        "url": "https://api.abuseipdb.com/api/v2/check"
    }
}

# Network Configuration
NETWORK_DEVICES = [
    {"name": "Patient Monitor 1", "type": "IoMT", "ip": "10.0.1.10"},
    {"name": "Patient Monitor 2", "type": "IoMT", "ip": "10.0.1.11"},
    {"name": "MRI Machine", "type": "IoMT", "ip": "10.0.1.20"},
    {"name": "CT Scanner", "type": "IoMT", "ip": "10.0.1.21"},
    {"name": "EHR Server", "type": "Server", "ip": "10.0.2.10"},
    {"name": "PACS Server", "type": "Server", "ip": "10.0.2.11"},
    {"name": "Admin Workstation 1", "type": "Workstation", "ip": "10.0.3.10"},
    {"name": "Doctor Workstation 1", "type": "Workstation", "ip": "10.0.3.20"},
    {"name": "Nurse Station 1", "type": "Workstation", "ip": "10.0.3.30"},
]

# Automated Response Configuration
RESPONSE_ACTIONS = {
    "low": ["log", "alert"],
    "medium": ["log", "alert", "notify_admin"],
    "high": ["log", "alert", "notify_admin", "isolate_device"],
    "critical": ["log", "alert", "notify_admin", "isolate_device", "block_ip"]
}

# Alert Thresholds
SEVERITY_THRESHOLDS = {
    "low": 0.3,
    "medium": 0.5,
    "high": 0.7,
    "critical": 0.9
}

# Compliance Configuration
COMPLIANCE_STANDARDS = ["HIPAA", "HITECH", "GDPR"]

# Simulation Configuration
SIMULATION_CONFIG = {
    "normal_traffic_rate": 100,  # events per minute
    "anomaly_injection_rate": 0.05,  # 5% anomaly rate
    "attack_scenarios": [
        "ddos",
        "unauthorized_access",
        "data_exfiltration",
        "malware_infection",
        "brute_force"
    ]
}

