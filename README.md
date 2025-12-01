# 🏥 Healthcare Security System

## Securing Healthcare in the Cloud: Advancing an AI-Driven Real-Time Anomaly Detection Network

**Course:** CISC 699-90-O-2025/Fall  
**Author:** Regwan Shaik  
**Institution:** Cure Health Care

---

## 📋 Project Overview

This project represents a comprehensive, next-generation healthcare cybersecurity solution that protects sensitive patient data and critical medical infrastructure through advanced AI-driven threat detection and automated response capabilities.

### Key Features

#### 🤖 **Hybrid AI Detection System**
- **Isolation Forest**: Fast, unsupervised anomaly detection
- **LSTM Networks**: Temporal sequence analysis for detecting slow-evolving attacks
- **Autoencoder**: Deep learning reconstruction for complex pattern recognition
- **Ensemble Voting**: Multi-model consensus for robust detection

#### 🌐 **Threat Intelligence Integration**
- Real-time IP reputation checking
- Integration with AlienVault OTX and AbuseIPDB (demo mode included)
- Indicators of Compromise (IoC) tracking
- Automated threat enrichment

#### 🛡️ **Automated Response Engine**
- Severity-based action escalation
- Device isolation and network segmentation
- IP blocking and access control modification
- Real-time alert generation and admin notification
- Forensic evidence preservation

#### 📊 **Compliance & Reporting**
- **HIPAA** compliance monitoring and reporting
- **HITECH** Act compliance tracking
- **GDPR** data protection compliance
- Automated forensics report generation
- Audit trail maintenance

#### 💻 **Interactive Dashboard**
- Real-time network monitoring
- Live threat visualization
- Model training and management interface
- Compliance report generation
- Response action controls

---

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 4GB+ RAM recommended
- Modern web browser

### Installation

1. **Clone or navigate to the project directory:**
```bash
cd /Users/anshika.gupta/New/Regwan
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the application:**
```bash
python3 -m streamlit run app.py
```

4. **Access the dashboard:**
The application will automatically open in your browser at `http://localhost:8501`

---

## 📖 User Guide

### First-Time Setup

1. **Launch the Application**
   - Run `streamlit run app.py`
   - The dashboard will open in your browser

2. **Train AI Models**
   - Navigate to "🤖 AI Models" page
   - Click "🚀 Train Models" or use "Quick Train" on the Dashboard
   - Wait for training to complete (~30-60 seconds)

3. **Start Monitoring**
   - Return to "🏠 Dashboard"
   - Click "🟢 Start Monitoring" to begin real-time detection
   - Generate test anomalies with "🎯 Generate Test Anomaly"

### Dashboard Navigation

#### 🏠 **Dashboard**
- Real-time network monitoring
- Live event stream
- System statistics and metrics
- Recent anomaly alerts
- Traffic generation controls

#### 🤖 **AI Models**
- **Training Tab**: Train models with custom parameters
- **Model Status Tab**: View training status and model details
- **Performance Tab**: Analyze model performance metrics

#### 🌐 **Threat Intelligence**
- **IP Lookup Tab**: Check IP reputation in real-time
- **Threat Statistics Tab**: View threat detection statistics
- IoC feed monitoring

#### 🛡️ **Automated Response**
- **Response Dashboard Tab**: View automated actions and statistics
- **Configuration Tab**: Manage response policies
- Manual unblock/restore controls

#### 📊 **Compliance Reports**
- **Compliance Tab**: Generate HIPAA/HITECH/GDPR reports
- **Forensics Tab**: Detailed incident analysis and recommendations

#### ⚙️ **Settings**
- Database management
- System configuration
- Network device management

---

## 🏗️ System Architecture

### Components

```
┌─────────────────────────────────────────────────┐
│           Streamlit Dashboard (app.py)          │
│  Real-time Monitoring │ AI Management │ Reports │
└────────────────┬────────────────────────────────┘
                 │
    ┌────────────┴────────────┐
    │                         │
┌───▼────────┐      ┌────────▼────────┐
│  AI Models │      │ Traffic         │
│  Ensemble  │      │ Simulator       │
├────────────┤      └─────────────────┘
│ • Isolation│
│   Forest   │      ┌─────────────────┐
│ • LSTM     │      │ Threat Intel    │
│ • AutoEnc  │      │ Integration     │
└────┬───────┘      └────────┬────────┘
     │                       │
     └───────────┬───────────┘
                 │
     ┌───────────▼───────────┐
     │  Response Engine      │
     │  • Isolate Device     │
     │  • Block IP           │
     │  • Alert & Notify     │
     └───────────┬───────────┘
                 │
     ┌───────────▼───────────┐
     │  SQLite Database      │
     │  • Events             │
     │  • Anomalies          │
     │  • Responses          │
     │  • Audit Trail        │
     └───────────────────────┘
```

### Data Flow

1. **Traffic Generation** → Simulated healthcare network traffic (IoMT devices, servers, workstations)
2. **Threat Enrichment** → IP reputation check via threat intelligence
3. **AI Detection** → Ensemble model analysis (3 models voting)
4. **Response Execution** → Automated defensive actions based on severity
5. **Logging & Compliance** → Database storage and audit trail
6. **Visualization** → Real-time dashboard updates

---

## 🔬 Technical Details

### AI Models

#### Isolation Forest
- **Purpose**: Fast, unsupervised anomaly detection
- **Algorithm**: Random forest-based isolation scoring
- **Features**: bytes_sent, bytes_received, packet_count, port
- **Output**: Binary classification + anomaly score

#### LSTM (Long Short-Term Memory)
- **Purpose**: Temporal pattern recognition
- **Architecture**: 2-layer LSTM with dropout
- **Sequence Length**: 10 events
- **Output**: Reconstruction error-based score

#### Autoencoder
- **Purpose**: Deep feature learning
- **Architecture**: Encoder (64→32→16) + Decoder (16→32→64)
- **Training**: Unsupervised reconstruction
- **Output**: Reconstruction error vs. threshold

### Network Simulation

#### Devices
- **IoMT Devices**: Patient monitors, MRI, CT scanners
- **Servers**: EHR, PACS systems
- **Workstations**: Admin, doctor, nurse stations

#### Attack Scenarios
1. **DDoS**: High volume traffic targeting servers
2. **Unauthorized Access**: Suspicious login attempts
3. **Data Exfiltration**: Large data transfers to external IPs
4. **Malware**: C&C server communication
5. **Brute Force**: Repeated authentication attempts

### Automated Response Actions

| Severity | Actions |
|----------|---------|
| **Low** | Log, Alert |
| **Medium** | Log, Alert, Notify Admin |
| **High** | Log, Alert, Notify Admin, Isolate Device |
| **Critical** | Log, Alert, Notify Admin, Isolate Device, Block IP |

---

## 📊 Database Schema

### Tables

#### network_events
- Event metadata, traffic statistics, device information
- Anomaly flags and severity levels

#### anomaly_detections
- Model predictions, confidence scores
- Feature importance and detection metadata

#### automated_responses
- Response actions, targets, status
- Execution details and timestamps

#### threat_intelligence
- IP reputation data, threat types
- Confidence scores and sources

#### audit_trail
- User actions, system events
- Compliance and accountability tracking

#### compliance_reports
- Generated report metadata
- Findings and compliance scores

---

## 🔧 Configuration

### config.py Settings

**AI Models:**
```python
ISOLATION_FOREST_CONFIG = {
    "contamination": 0.1,
    "n_estimators": 100
}
```

**Response Actions:**
```python
RESPONSE_ACTIONS = {
    "critical": ["log", "alert", "notify_admin", 
                 "isolate_device", "block_ip"]
}
```

**Network Devices:**
- Customize in `config.py` NETWORK_DEVICES list
- Add new devices with name, type, and IP

---

## 📈 Use Cases

### Real-Time Threat Detection
Monitor live network traffic and detect anomalies as they occur with sub-second latency.

### Incident Response Training
Generate realistic attack scenarios for security team training and incident response drills.

### Compliance Auditing
Generate automated compliance reports for HIPAA, HITECH, and GDPR audits.

### Threat Intelligence
Enrich security events with external threat data for better context and faster response.

### Forensic Analysis
Detailed post-incident analysis with timeline reconstruction and attack pattern identification.

---

## 🛠️ Customization

### Adding New Attack Scenarios

Edit `traffic_simulator.py`:

```python
def generate_custom_attack(self) -> Dict:
    event = {
        'timestamp': datetime.now(),
        'source_ip': 'attacker_ip',
        'is_anomaly': True,
        'severity': 'high',
        'details': {'scenario': 'custom_attack'}
    }
    return event
```

### Integrating Real Threat Intel APIs

Edit `threat_intelligence.py` and add your API keys:

```bash
export ALIENVAULT_API_KEY="your_key_here"
export ABUSEIPDB_API_KEY="your_key_here"
```

### Custom Response Actions

Edit `automated_response.py`:

```python
def _action_custom(self, anomaly: Dict, event: Dict) -> Dict:
    # Your custom response logic
    return response_dict
```

---

## 📚 Project Structure

```
Regwan/
├── app.py                      # Main Streamlit dashboard
├── config.py                   # Configuration settings
├── database.py                 # SQLite database operations
├── traffic_simulator.py        # Network traffic generation
├── ai_models.py                # AI model ensemble
├── threat_intelligence.py      # Threat intel integration
├── automated_response.py       # Response automation
├── compliance_reports.py       # Compliance & forensics
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── healthcare_security.db      # SQLite database (auto-generated)
```

---

## 🎯 Key Achievements

✅ **Hybrid AI Architecture** - Multiple models for robust detection  
✅ **Real-Time Processing** - Sub-second detection and response  
✅ **Automated Defense** - Severity-based autonomous actions  
✅ **Threat Intelligence** - External feed integration  
✅ **Compliance Ready** - HIPAA/HITECH/GDPR reporting  
✅ **Production Architecture** - Scalable, modular design  
✅ **Interactive Dashboard** - User-friendly Streamlit interface  
✅ **Comprehensive Logging** - Full audit trail and forensics  

---

## 🚨 Security Considerations

### For Production Deployment

1. **Authentication**: Add user authentication (OAuth, SAML)
2. **Encryption**: Enable TLS/SSL for dashboard access
3. **API Keys**: Use secure key management (AWS Secrets Manager)
4. **Network Isolation**: Deploy in isolated VPC with security groups
5. **Backup**: Regular database backups and disaster recovery
6. **Monitoring**: CloudWatch/Prometheus integration
7. **Compliance**: Regular security audits and penetration testing

---

## 📝 Future Enhancements

- [ ] Integration with real AWS services (CloudTrail, GuardDuty)
- [ ] Support for additional threat intel sources
- [ ] Advanced machine learning models (Transformers, GNN)
- [ ] Mobile app for alerts and monitoring
- [ ] Integration with SIEM systems (Splunk, ELK)
- [ ] Blockchain-based audit logging
- [ ] Federated learning for privacy-preserving AI

---

## 🤝 Support & Contact

**Project Author:** Regwan Shaik  
**Course:** CISC 699-90-O-2025/Fall  
**Institution:** Cure Health Care

For questions or issues, please refer to the course materials or contact your instructor.

---

## 📄 License

This project is developed for educational purposes as part of the CISC 699 graduate course.

---

## 🙏 Acknowledgments

- **Cure Health Care** for the project opportunity
- **Course Instructor** for guidance and support
- **Open Source Community** for excellent ML/AI libraries
- **Healthcare Security Researchers** for domain expertise

---

## 📖 References

1. HIPAA Security Rule - [HHS.gov](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
2. HITECH Act - [HealthIT.gov](https://www.healthit.gov/)
3. GDPR - [GDPR.eu](https://gdpr.eu/)
4. Isolation Forest Paper - Liu et al. (2008)
5. LSTM Networks - Hochreiter & Schmidhuber (1997)
6. Healthcare Cybersecurity Best Practices - NIST Cybersecurity Framework

---

**🏥 Built with ❤️ for Healthcare Security**

*Protecting patient data, one anomaly at a time.*

"# CISC-699-Applied-Project" 
