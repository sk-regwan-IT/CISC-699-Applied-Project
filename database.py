"""
Database module for Healthcare Security System
Handles logging, audit trails, and data persistence
"""
import sqlite3
from datetime import datetime
import pandas as pd
from typing import List, Dict, Optional
import json
import numpy as np
from config import DATABASE_PATH


def convert_to_json_serializable(obj):
    """Convert NumPy types to native Python types for JSON serialization"""
    if isinstance(obj, np.bool_):
        return bool(obj)
    elif isinstance(obj, (np.int_, np.intc, np.intp, np.int8, np.int16, np.int32, np.int64)):
        return int(obj)
    elif isinstance(obj, (np.float_, np.float16, np.float32, np.float64)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_to_json_serializable(value) for key, value in obj.items()}
    elif isinstance(obj, (list, tuple)):
        return [convert_to_json_serializable(item) for item in obj]
    return obj


class SecurityDatabase:
    def __init__(self, db_path: str = DATABASE_PATH):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Create database connection"""
        return sqlite3.connect(self.db_path, check_same_thread=False)
    
    def init_database(self):
        """Initialize database schema"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Network Events Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS network_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                source_ip TEXT NOT NULL,
                destination_ip TEXT NOT NULL,
                port INTEGER,
                protocol TEXT,
                bytes_sent INTEGER,
                bytes_received INTEGER,
                packet_count INTEGER,
                device_name TEXT,
                device_type TEXT,
                is_anomaly BOOLEAN DEFAULT 0,
                anomaly_score REAL,
                severity TEXT,
                details TEXT
            )
        """)
        
        # Anomaly Detections Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS anomaly_detections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                event_id INTEGER,
                model_name TEXT NOT NULL,
                anomaly_score REAL NOT NULL,
                severity TEXT NOT NULL,
                confidence REAL,
                features TEXT,
                FOREIGN KEY (event_id) REFERENCES network_events(id)
            )
        """)
        
        # Automated Responses Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS automated_responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                anomaly_id INTEGER,
                action_type TEXT NOT NULL,
                target TEXT,
                status TEXT,
                details TEXT,
                FOREIGN KEY (anomaly_id) REFERENCES anomaly_detections(id)
            )
        """)
        
        # Threat Intelligence Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS threat_intelligence (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                ip_address TEXT NOT NULL,
                threat_type TEXT,
                severity TEXT,
                source TEXT,
                confidence REAL,
                details TEXT
            )
        """)
        
        # Audit Trail Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                user TEXT,
                action TEXT NOT NULL,
                resource TEXT,
                status TEXT,
                ip_address TEXT,
                details TEXT
            )
        """)
        
        # Compliance Reports Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS compliance_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                report_type TEXT NOT NULL,
                standard TEXT,
                period_start DATETIME,
                period_end DATETIME,
                findings TEXT,
                status TEXT
            )
        """)
        
        conn.commit()
        conn.close()
    
    def log_network_event(self, event: Dict) -> int:
        """Log a network event"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Convert to JSON-serializable format
        details = convert_to_json_serializable(event.get('details', {}))
        
        cursor.execute("""
            INSERT INTO network_events 
            (source_ip, destination_ip, port, protocol, bytes_sent, bytes_received,
             packet_count, device_name, device_type, is_anomaly, anomaly_score, severity, details)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event.get('source_ip'),
            event.get('destination_ip'),
            event.get('port'),
            event.get('protocol'),
            event.get('bytes_sent'),
            event.get('bytes_received'),
            event.get('packet_count'),
            event.get('device_name'),
            event.get('device_type'),
            bool(event.get('is_anomaly', False)),
            event.get('anomaly_score'),
            event.get('severity'),
            json.dumps(details)
        ))
        
        event_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return event_id
    
    def log_anomaly(self, anomaly: Dict) -> int:
        """Log an anomaly detection"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Convert features to JSON-serializable format
        features = convert_to_json_serializable(anomaly.get('features', {}))
        
        cursor.execute("""
            INSERT INTO anomaly_detections 
            (event_id, model_name, anomaly_score, severity, confidence, features)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            anomaly.get('event_id'),
            anomaly.get('model_name'),
            anomaly.get('anomaly_score'),
            anomaly.get('severity'),
            anomaly.get('confidence'),
            json.dumps(features)
        ))
        
        anomaly_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return anomaly_id
    
    def log_response(self, response: Dict) -> int:
        """Log an automated response action"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Convert to JSON-serializable format
        details = convert_to_json_serializable(response.get('details', {}))
        
        cursor.execute("""
            INSERT INTO automated_responses 
            (anomaly_id, action_type, target, status, details)
            VALUES (?, ?, ?, ?, ?)
        """, (
            response.get('anomaly_id'),
            response.get('action_type'),
            response.get('target'),
            response.get('status'),
            json.dumps(details)
        ))
        
        response_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return response_id
    
    def log_threat_intel(self, threat: Dict) -> int:
        """Log threat intelligence data"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Convert to JSON-serializable format
        details = convert_to_json_serializable(threat.get('details', {}))
        
        cursor.execute("""
            INSERT INTO threat_intelligence 
            (ip_address, threat_type, severity, source, confidence, details)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            threat.get('ip_address'),
            threat.get('threat_type'),
            threat.get('severity'),
            threat.get('source'),
            threat.get('confidence'),
            json.dumps(details)
        ))
        
        threat_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return threat_id
    
    def log_audit(self, audit: Dict) -> int:
        """Log audit trail entry"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Convert to JSON-serializable format
        details = convert_to_json_serializable(audit.get('details', {}))
        
        cursor.execute("""
            INSERT INTO audit_trail 
            (user, action, resource, status, ip_address, details)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            audit.get('user'),
            audit.get('action'),
            audit.get('resource'),
            audit.get('status'),
            audit.get('ip_address'),
            json.dumps(details)
        ))
        
        audit_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return audit_id
    
    def get_recent_events(self, limit: int = 100) -> pd.DataFrame:
        """Get recent network events"""
        conn = self.get_connection()
        query = f"SELECT * FROM network_events ORDER BY timestamp DESC LIMIT {limit}"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    
    def get_recent_anomalies(self, limit: int = 100) -> pd.DataFrame:
        """Get recent anomalies"""
        conn = self.get_connection()
        query = f"SELECT * FROM anomaly_detections ORDER BY timestamp DESC LIMIT {limit}"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    
    def get_statistics(self) -> Dict:
        """Get system statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        # Total events
        cursor.execute("SELECT COUNT(*) FROM network_events")
        stats['total_events'] = cursor.fetchone()[0]
        
        # Total anomalies
        cursor.execute("SELECT COUNT(*) FROM anomaly_detections")
        stats['total_anomalies'] = cursor.fetchone()[0]
        
        # Anomalies by severity
        cursor.execute("""
            SELECT severity, COUNT(*) 
            FROM anomaly_detections 
            GROUP BY severity
        """)
        stats['anomalies_by_severity'] = dict(cursor.fetchall())
        
        # Recent threats (last 24 hours)
        cursor.execute("""
            SELECT COUNT(*) 
            FROM threat_intelligence 
            WHERE timestamp > datetime('now', '-1 day')
        """)
        stats['recent_threats'] = cursor.fetchone()[0]
        
        # Automated responses
        cursor.execute("SELECT COUNT(*) FROM automated_responses")
        stats['total_responses'] = cursor.fetchone()[0]
        
        conn.close()
        return stats
    
    def get_compliance_data(self, days: int = 30) -> Dict:
        """Get compliance-related data"""
        conn = self.get_connection()
        
        # Get events and anomalies for the period
        events_query = f"""
            SELECT COUNT(*) as total, 
                   SUM(CASE WHEN is_anomaly THEN 1 ELSE 0 END) as anomalies
            FROM network_events 
            WHERE timestamp > datetime('now', '-{days} day')
        """
        
        cursor = conn.cursor()
        cursor.execute(events_query)
        result = cursor.fetchone()
        
        data = {
            'period_days': days,
            'total_events': result[0],
            'total_anomalies': result[1],
            'anomaly_rate': (result[1] / result[0] * 100) if result[0] > 0 else 0
        }
        
        conn.close()
        return data
    
    def clear_old_data(self, days: int = 90):
        """Clear data older than specified days (for maintenance)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        tables = ['network_events', 'anomaly_detections', 'automated_responses', 
                  'threat_intelligence', 'audit_trail']
        
        for table in tables:
            cursor.execute(f"""
                DELETE FROM {table} 
                WHERE timestamp < datetime('now', '-{days} day')
            """)
        
        conn.commit()
        conn.close()

