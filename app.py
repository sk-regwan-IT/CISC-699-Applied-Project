"""
Healthcare Security System - Main Streamlit Dashboard
Real-time AI-Driven Anomaly Detection for Cure Health Care
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import numpy as np

# Import custom modules
from database import SecurityDatabase
from traffic_simulator import TrafficSimulator
from ai_models import ModelEnsemble
from threat_intelligence import ThreatIntelligence
from automated_response import AutomatedResponseEngine
from compliance_reports import ComplianceReporter

# Page configuration
st.set_page_config(
    page_title="Healthcare Security System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .alert-critical {
        background-color: #ff4b4b;
        color: white;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .alert-high {
        background-color: #ffa500;
        color: white;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .alert-normal {
        background-color: #28a745;
        color: white;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    if 'db' not in st.session_state:
        st.session_state.db = SecurityDatabase()
    if 'simulator' not in st.session_state:
        st.session_state.simulator = TrafficSimulator()
    if 'models' not in st.session_state:
        st.session_state.models = ModelEnsemble()
    if 'threat_intel' not in st.session_state:
        st.session_state.threat_intel = ThreatIntelligence()
    if 'response_engine' not in st.session_state:
        st.session_state.response_engine = AutomatedResponseEngine(st.session_state.db)
    if 'compliance' not in st.session_state:
        st.session_state.compliance = ComplianceReporter(st.session_state.db)
    if 'monitoring_active' not in st.session_state:
        st.session_state.monitoring_active = False
    if 'event_buffer' not in st.session_state:
        st.session_state.event_buffer = []

init_session_state()

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x80/667eea/ffffff?text=Cure+HealthCare", use_column_width=True)
    st.markdown("### 🏥 Healthcare Security System")
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "🤖 AI Models", "🌐 Threat Intelligence", 
         "🛡️ Automated Response", "📊 Compliance Reports", "⚙️ Settings"]
    )
    
    st.markdown("---")
    st.markdown("### System Status")
    
    # System metrics
    stats = st.session_state.db.get_statistics()
    st.metric("Total Events", stats['total_events'])
    st.metric("Total Anomalies", stats['total_anomalies'])
    st.metric("Models Trained", "✓" if st.session_state.models.is_trained else "✗")
    
    st.markdown("---")
    st.markdown("**Regwan Shaik**")
    st.markdown("CISC 699-90 - Fall 2025")

# Main content
st.markdown('<div class="main-header">🏥 Cure Health Care - Security Operations Center</div>', unsafe_allow_html=True)

# ==================== DASHBOARD PAGE ====================
if page == "🏠 Dashboard":
    # Training check
    if not st.session_state.models.is_trained:
        st.warning("⚠️ AI models are not trained yet. Please go to 'AI Models' page to train them.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🚀 Quick Train Models (Demo Data)", type="primary"):
                with st.spinner("Generating training data and training models..."):
                    # Generate historical data
                    historical_data = st.session_state.simulator.generate_historical_data(days=3, events_per_day=500)
                    
                    # Train models
                    st.session_state.models.train_all(historical_data)
                    
                    # Save to database
                    for _, event in historical_data.iterrows():
                        st.session_state.db.log_network_event(event.to_dict())
                    
                    st.success("✓ Models trained successfully!")
                    st.rerun()
    else:
        # Real-time monitoring section
        st.markdown("## 📡 Real-Time Network Monitoring")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            monitoring_button = st.button(
                "🟢 Start Monitoring" if not st.session_state.monitoring_active else "🔴 Stop Monitoring",
                type="primary"
            )
            if monitoring_button:
                st.session_state.monitoring_active = not st.session_state.monitoring_active
                if st.session_state.monitoring_active:
                    st.success("Monitoring started!")
                else:
                    st.info("Monitoring stopped!")
        
        with col2:
            if st.button("🎯 Generate Test Anomaly"):
                # Generate an anomalous event
                event = st.session_state.simulator.generate_event(force_anomaly=True)
                
                # Enrich with threat intelligence
                event = st.session_state.threat_intel.enrich_event(event)
                
                # Get AI prediction
                prediction = st.session_state.models.predict(event, st.session_state.event_buffer)
                event.update(prediction)
                
                # Log to database
                event_id = st.session_state.db.log_network_event(event)
                
                # Log anomaly
                anomaly = {
                    'event_id': event_id,
                    'model_name': 'ensemble',
                    'anomaly_score': prediction['anomaly_score'],
                    'severity': prediction['severity'],
                    'confidence': prediction['confidence'],
                    'features': prediction['model_predictions']
                }
                anomaly_id = st.session_state.db.log_anomaly(anomaly)
                anomaly['id'] = anomaly_id
                
                # Execute automated response
                if prediction['is_anomaly']:
                    responses = st.session_state.response_engine.execute_response(anomaly, event)
                
                st.success(f"Generated {event['details']['scenario']} anomaly!")
                st.rerun()
        
        with col3:
            if st.button("📊 Generate Normal Traffic"):
                # Generate multiple normal events
                for _ in range(10):
                    event = st.session_state.simulator.generate_normal_event()
                    event = st.session_state.threat_intel.enrich_event(event)
                    st.session_state.db.log_network_event(event)
                st.success("Generated 10 normal traffic events!")
                st.rerun()
        
        # Real-time event stream
        if st.session_state.monitoring_active:
            event_placeholder = st.empty()
            
            # Generate and process event
            event = st.session_state.simulator.generate_event()
            event = st.session_state.threat_intel.enrich_event(event)
            
            # Get AI prediction
            prediction = st.session_state.models.predict(event, st.session_state.event_buffer)
            event.update(prediction)
            
            # Add to buffer
            st.session_state.event_buffer.append(event)
            if len(st.session_state.event_buffer) > 50:
                st.session_state.event_buffer.pop(0)
            
            # Log to database
            event_id = st.session_state.db.log_network_event(event)
            
            # If anomaly detected, trigger response
            if prediction['is_anomaly']:
                anomaly = {
                    'event_id': event_id,
                    'model_name': 'ensemble',
                    'anomaly_score': prediction['anomaly_score'],
                    'severity': prediction['severity'],
                    'confidence': prediction['confidence'],
                    'features': prediction['model_predictions']
                }
                anomaly_id = st.session_state.db.log_anomaly(anomaly)
                anomaly['id'] = anomaly_id
                
                responses = st.session_state.response_engine.execute_response(anomaly, event)
            
            # Display event
            if event['is_anomaly']:
                event_placeholder.error(f"🚨 ANOMALY DETECTED: {event['severity'].upper()} - {event.get('details', {}).get('scenario', 'unknown')} from {event['source_ip']}")
            else:
                event_placeholder.info(f"✓ Normal traffic: {event['source_ip']} → {event['destination_ip']}")
            
            time.sleep(0.5)
            st.rerun()
        
        st.markdown("---")
        
        # Statistics Overview
        st.markdown("## 📊 System Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        stats = st.session_state.db.get_statistics()
        
        with col1:
            st.metric("📦 Total Events", f"{stats['total_events']:,}")
        
        with col2:
            st.metric("⚠️ Total Anomalies", f"{stats['total_anomalies']:,}")
        
        with col3:
            anomaly_rate = (stats['total_anomalies'] / stats['total_events'] * 100) if stats['total_events'] > 0 else 0
            st.metric("📈 Anomaly Rate", f"{anomaly_rate:.2f}%")
        
        with col4:
            st.metric("🛡️ Auto Responses", f"{stats['total_responses']:,}")
        
        # Recent anomalies
        st.markdown("## 🚨 Recent Anomalies")
        
        recent_anomalies = st.session_state.db.get_recent_anomalies(limit=10)
        if not recent_anomalies.empty:
            # Display as table
            display_df = recent_anomalies[['timestamp', 'model_name', 'anomaly_score', 'severity', 'confidence']].copy()
            display_df['anomaly_score'] = display_df['anomaly_score'].round(3)
            display_df['confidence'] = display_df['confidence'].round(3)
            st.dataframe(display_df, use_container_width=True)
        else:
            st.info("No anomalies detected yet.")
        
        # Visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📊 Anomalies by Severity")
            if stats['anomalies_by_severity']:
                fig = px.pie(
                    values=list(stats['anomalies_by_severity'].values()),
                    names=list(stats['anomalies_by_severity'].keys()),
                    color_discrete_sequence=px.colors.sequential.RdBu
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data available yet.")
        
        with col2:
            st.markdown("### 📈 Events Over Time")
            recent_events = st.session_state.db.get_recent_events(limit=100)
            if not recent_events.empty:
                events_by_time = recent_events.groupby(pd.to_datetime(recent_events['timestamp']).dt.floor('5min')).size().reset_index()
                events_by_time.columns = ['Time', 'Count']
                fig = px.line(events_by_time, x='Time', y='Count', markers=True)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data available yet.")

# ==================== AI MODELS PAGE ====================
elif page == "🤖 AI Models":
    st.markdown("## 🤖 AI Model Management")
    
    tab1, tab2, tab3 = st.tabs(["📚 Training", "🔍 Model Status", "📊 Performance"])
    
    with tab1:
        st.markdown("### Train AI Models")
        st.markdown("""
        Train the hybrid AI ensemble including:
        - **Isolation Forest**: Fast anomaly detection
        - **LSTM**: Sequence-based temporal analysis
        - **Autoencoder**: Deep learning reconstruction
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            days = st.slider("Training Data Period (days)", 1, 30, 7)
            events_per_day = st.slider("Events per Day", 100, 2000, 500)
        
        with col2:
            st.markdown("**Training Configuration**")
            st.info(f"""
            - Total Events: {days * events_per_day:,}
            - Models: 3 (Isolation Forest, LSTM, Autoencoder)
            - Estimated Time: ~30-60 seconds
            """)
        
        if st.button("🚀 Train Models", type="primary"):
            with st.spinner("Generating training data..."):
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Generate data
                status_text.text("Generating historical data...")
                progress_bar.progress(20)
                historical_data = st.session_state.simulator.generate_historical_data(days=days, events_per_day=events_per_day)
                
                # Train models
                status_text.text("Training AI models...")
                progress_bar.progress(40)
                st.session_state.models.train_all(historical_data)
                progress_bar.progress(80)
                
                # Save to database
                status_text.text("Saving to database...")
                for _, event in historical_data.iterrows():
                    st.session_state.db.log_network_event(event.to_dict())
                
                progress_bar.progress(100)
                status_text.text("Training complete!")
                
                st.success("✓ All models trained successfully!")
                time.sleep(1)
                st.rerun()
    
    with tab2:
        st.markdown("### 🔍 Model Status")
        
        if st.session_state.models.is_trained:
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("#### Isolation Forest")
                st.success("✓ Trained")
                st.metric("Estimators", "100")
                st.metric("Contamination", "10%")
            
            with col2:
                st.markdown("#### LSTM Network")
                st.success("✓ Trained")
                st.metric("Hidden Units", "64")
                st.metric("Sequence Length", "10")
            
            with col3:
                st.markdown("#### Autoencoder")
                st.success("✓ Trained")
                st.metric("Encoding Dim", "16")
                st.metric("Threshold Percentile", "95")
            
            st.markdown("---")
            
            # Training history
            if st.session_state.models.training_history:
                st.markdown("### 📜 Training History")
                history_df = pd.DataFrame(st.session_state.models.training_history)
                st.dataframe(history_df, use_container_width=True)
            
            # Model actions
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save Models"):
                    st.session_state.models.save_models()
                    st.success("Models saved!")
            with col2:
                if st.button("📁 Load Models"):
                    if st.session_state.models.load_models():
                        st.success("Models loaded!")
                    else:
                        st.error("No saved models found!")
        else:
            st.warning("⚠️ Models not trained yet. Please train them first.")
    
    with tab3:
        st.markdown("### 📊 Model Performance")
        
        if st.session_state.models.is_trained:
            recent_anomalies = st.session_state.db.get_recent_anomalies(limit=100)
            
            if not recent_anomalies.empty:
                # Model agreement analysis
                st.markdown("#### Model Ensemble Analysis")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Confidence Distribution**")
                    fig = px.histogram(recent_anomalies, x='confidence', nbins=20)
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.markdown("**Anomaly Score Distribution**")
                    fig = px.histogram(recent_anomalies, x='anomaly_score', nbins=20)
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No detection data available yet. Generate some traffic first.")
        else:
            st.warning("⚠️ Models not trained yet.")

# ==================== THREAT INTELLIGENCE PAGE ====================
elif page == "🌐 Threat Intelligence":
    st.markdown("## 🌐 Threat Intelligence")
    
    tab1, tab2 = st.tabs(["🔍 IP Lookup", "📊 Threat Statistics"])
    
    with tab1:
        st.markdown("### 🔍 IP Reputation Lookup")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            ip_address = st.text_input("Enter IP Address", placeholder="203.0.113.45")
        
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            lookup_button = st.button("🔍 Check Reputation", type="primary")
        
        if lookup_button and ip_address:
            with st.spinner("Checking threat intelligence sources..."):
                result = st.session_state.threat_intel.check_ip_reputation(ip_address)
                
                if result['is_malicious']:
                    st.error(f"⚠️ MALICIOUS IP DETECTED: {ip_address}")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Threat Type", result['threat_type'])
                    with col2:
                        st.metric("Severity", result['severity'].upper())
                    with col3:
                        st.metric("Confidence", f"{result['confidence']*100:.1f}%")
                    
                    st.json(result)
                else:
                    st.success(f"✓ IP {ip_address} appears to be clean")
                    st.info("No threat intelligence found for this IP")
        
        st.markdown("---")
        
        # IoC Feed
        st.markdown("### 📋 Indicators of Compromise (IoC)")
        ioc_feed = st.session_state.threat_intel.get_ioc_feed()
        
        if ioc_feed:
            ioc_df = pd.DataFrame(ioc_feed)
            st.dataframe(ioc_df, use_container_width=True)
        else:
            st.info("No IoCs in feed")
    
    with tab2:
        st.markdown("### 📊 Threat Statistics")
        
        threat_stats = st.session_state.threat_intel.get_threat_statistics()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("IPs Checked", threat_stats['total_ips_checked'])
        with col2:
            st.metric("Malicious Found", threat_stats['malicious_ips_found'])
        with col3:
            detection_rate = (threat_stats['malicious_ips_found'] / threat_stats['total_ips_checked'] * 100) if threat_stats['total_ips_checked'] > 0 else 0
            st.metric("Detection Rate", f"{detection_rate:.1f}%")
        
        if threat_stats['threat_types']:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Threat Types")
                fig = px.bar(
                    x=list(threat_stats['threat_types'].keys()),
                    y=list(threat_stats['threat_types'].values())
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("#### Severity Distribution")
                fig = px.pie(
                    values=list(threat_stats['severity_distribution'].values()),
                    names=list(threat_stats['severity_distribution'].keys())
                )
                st.plotly_chart(fig, use_container_width=True)

# ==================== AUTOMATED RESPONSE PAGE ====================
elif page == "🛡️ Automated Response":
    st.markdown("## 🛡️ Automated Response System")
    
    tab1, tab2 = st.tabs(["📊 Response Dashboard", "⚙️ Configuration"])
    
    with tab1:
        st.markdown("### 📊 Response Statistics")
        
        response_stats = st.session_state.response_engine.get_response_statistics()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Responses", response_stats['total_responses'])
        with col2:
            st.metric("Success Rate", f"{response_stats['success_rate']:.1f}%")
        with col3:
            st.metric("Isolated Devices", response_stats['active_isolations'])
        with col4:
            st.metric("Blocked IPs", response_stats['blocked_ips'])
        
        # Response types chart
        if response_stats['responses_by_type']:
            st.markdown("### 📈 Response Actions Breakdown")
            fig = px.bar(
                x=list(response_stats['responses_by_type'].keys()),
                y=list(response_stats['responses_by_type'].values()),
                labels={'x': 'Action Type', 'y': 'Count'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Recent responses
        st.markdown("### 🕐 Recent Response Actions")
        recent_responses = st.session_state.response_engine.get_recent_responses(limit=10)
        
        if recent_responses:
            for response in recent_responses:
                severity_color = {
                    'critical': '🔴',
                    'high': '🟠',
                    'medium': '🟡',
                    'low': '🟢'
                }.get(response.get('details', {}).get('severity', 'low'), '⚪')
                
                with st.expander(f"{severity_color} {response['action_type'].upper()} - {response['target']} - {response['status']}"):
                    st.json(response)
        else:
            st.info("No automated responses yet.")
        
        # Management actions
        st.markdown("### 🎛️ Response Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Unblock IP")
            ip_to_unblock = st.text_input("IP Address to Unblock")
            if st.button("🔓 Unblock IP"):
                if st.session_state.response_engine.unblock_ip(ip_to_unblock):
                    st.success(f"IP {ip_to_unblock} unblocked!")
                else:
                    st.warning(f"IP {ip_to_unblock} was not blocked.")
        
        with col2:
            st.markdown("#### Restore Device")
            device_to_restore = st.text_input("Device IP to Restore")
            if st.button("🔓 Restore Device"):
                if st.session_state.response_engine.unisolate_device(device_to_restore):
                    st.success(f"Device {device_to_restore} restored!")
                else:
                    st.warning(f"Device {device_to_restore} was not isolated.")
    
    with tab2:
        st.markdown("### ⚙️ Response Configuration")
        st.json(RESPONSE_ACTIONS)

# ==================== COMPLIANCE REPORTS PAGE ====================
elif page == "📊 Compliance Reports":
    st.markdown("## 📊 Compliance & Forensics Reports")
    
    tab1, tab2 = st.tabs(["📋 Compliance", "🔬 Forensics"])
    
    with tab1:
        st.markdown("### 📋 Compliance Reports")
        
        col1, col2 = st.columns(2)
        
        with col1:
            standard = st.selectbox("Select Compliance Standard", ["HIPAA", "HITECH", "GDPR"])
        with col2:
            period_days = st.slider("Reporting Period (days)", 7, 90, 30)
        
        if st.button("📊 Generate Report", type="primary"):
            with st.spinner(f"Generating {standard} compliance report..."):
                if standard == "HIPAA":
                    report = st.session_state.compliance.generate_hipaa_report(days=period_days)
                elif standard == "HITECH":
                    report = st.session_state.compliance.generate_hitech_report(days=period_days)
                else:
                    report = st.session_state.compliance.generate_gdpr_report(days=period_days)
                
                # Display report
                st.markdown(f"## {standard} Compliance Report")
                st.markdown(f"**Generated:** {report['generated_at']}")
                st.markdown(f"**Period:** {report['period_days']} days")
                st.markdown(f"**Compliance Score:** {report['compliance_score']}%")
                
                # Progress bar for compliance score
                st.progress(report['compliance_score'] / 100)
                
                # Display sections
                for section_name, section_data in report['sections'].items():
                    with st.expander(f"📄 {section_name.replace('_', ' ').title()}", expanded=True):
                        st.markdown(f"**Requirement:** {section_data.get('requirement', 'N/A')}")
                        
                        status = section_data.get('status', 'unknown')
                        if status == 'compliant':
                            st.success(f"✓ Status: {status.upper()}")
                        else:
                            st.error(f"✗ Status: {status.upper()}")
                        
                        st.markdown("**Findings:**")
                        for finding in section_data.get('findings', []):
                            st.markdown(f"- {finding}")
                        
                        # Display additional metrics
                        for key, value in section_data.items():
                            if key not in ['requirement', 'status', 'findings']:
                                st.metric(key.replace('_', ' ').title(), value)
    
    with tab2:
        st.markdown("### 🔬 Forensics Analysis")
        
        if st.button("🔍 Generate Forensics Report", type="primary"):
            with st.spinner("Analyzing security events..."):
                report = st.session_state.compliance.generate_forensics_report()
                
                st.markdown("## 🔬 Forensics Report")
                st.markdown(f"**Generated:** {report['generated_at']}")
                
                # Timeline
                if report['timeline']:
                    st.markdown("### 📅 Event Timeline")
                    timeline_df = pd.DataFrame(report['timeline'])
                    st.dataframe(timeline_df, use_container_width=True)
                
                # Affected assets
                if report['affected_assets']:
                    st.markdown("### 💻 Affected Assets")
                    assets_df = pd.DataFrame(report['affected_assets'])
                    st.dataframe(assets_df, use_container_width=True)
                
                # Attack patterns
                if report['attack_patterns']:
                    st.markdown("### 🎯 Attack Patterns")
                    st.json(report['attack_patterns'])
                
                # Recommendations
                if report['recommendations']:
                    st.markdown("### 💡 Recommendations")
                    for i, rec in enumerate(report['recommendations'], 1):
                        st.markdown(f"{i}. {rec}")

# ==================== SETTINGS PAGE ====================
elif page == "⚙️ Settings":
    st.markdown("## ⚙️ System Settings")
    
    tab1, tab2 = st.tabs(["🗄️ Database", "🔧 Configuration"])
    
    with tab1:
        st.markdown("### 🗄️ Database Management")
        
        stats = st.session_state.db.get_statistics()
        
        st.info(f"""
        **Database Statistics:**
        - Total Events: {stats['total_events']:,}
        - Total Anomalies: {stats['total_anomalies']:,}
        - Total Responses: {stats['total_responses']:,}
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Clear Old Data (90+ days)"):
                with st.spinner("Cleaning database..."):
                    st.session_state.db.clear_old_data(days=90)
                    st.success("Old data cleared!")
        
        with col2:
            if st.button("📊 View Database Schema"):
                st.code("""
                Tables:
                - network_events
                - anomaly_detections
                - automated_responses
                - threat_intelligence
                - audit_trail
                - compliance_reports
                """)
    
    with tab2:
        st.markdown("### 🔧 System Configuration")
        
        st.markdown("#### Network Devices")
        devices_df = pd.DataFrame(NETWORK_DEVICES)
        st.dataframe(devices_df, use_container_width=True)
        
        st.markdown("#### AI Model Configuration")
        st.json({
            "Isolation Forest": ISOLATION_FOREST_CONFIG,
            "LSTM": LSTM_CONFIG,
            "Autoencoder": AUTOENCODER_CONFIG
        })

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>🏥 <strong>Cure Health Care - Security System</strong></p>
    <p>Securing Healthcare in the Cloud: AI-Driven Real-Time Anomaly Detection</p>
    <p><strong>Regwan Shaik</strong> | CISC 699-90 | Fall 2025</p>
</div>
""", unsafe_allow_html=True)

