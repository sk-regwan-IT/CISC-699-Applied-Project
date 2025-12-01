"""
Enhanced Network Traffic Simulator
Generates massive amounts of realistic healthcare network traffic
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
from typing import Dict, List
from config import NETWORK_DEVICES


class EnhancedTrafficSimulator:
    def __init__(self):
        # Expanded device list
        self.devices = NETWORK_DEVICES + [
            {"name": "Patient Monitor 3", "type": "IoMT", "ip": "10.0.1.12"},
            {"name": "Patient Monitor 4", "type": "IoMT", "ip": "10.0.1.13"},
            {"name": "Patient Monitor 5", "type": "IoMT", "ip": "10.0.1.14"},
            {"name": "Ventilator 1", "type": "IoMT", "ip": "10.0.1.30"},
            {"name": "Ventilator 2", "type": "IoMT", "ip": "10.0.1.31"},
            {"name": "Infusion Pump 1", "type": "IoMT", "ip": "10.0.1.40"},
            {"name": "Infusion Pump 2", "type": "IoMT", "ip": "10.0.1.41"},
            {"name": "Infusion Pump 3", "type": "IoMT", "ip": "10.0.1.42"},
            {"name": "X-Ray System", "type": "IoMT", "ip": "10.0.1.22"},
            {"name": "Ultrasound System", "type": "IoMT", "ip": "10.0.1.23"},
            {"name": "Lab Analyzer 1", "type": "IoMT", "ip": "10.0.1.50"},
            {"name": "Lab Analyzer 2", "type": "IoMT", "ip": "10.0.1.51"},
            {"name": "Pharmacy System", "type": "Server", "ip": "10.0.2.12"},
            {"name": "Billing Server", "type": "Server", "ip": "10.0.2.13"},
            {"name": "Database Server", "type": "Server", "ip": "10.0.2.14"},
            {"name": "Web Server", "type": "Server", "ip": "10.0.2.15"},
            {"name": "File Server", "type": "Server", "ip": "10.0.2.16"},
            {"name": "Doctor Workstation 2", "type": "Workstation", "ip": "10.0.3.21"},
            {"name": "Doctor Workstation 3", "type": "Workstation", "ip": "10.0.3.22"},
            {"name": "Nurse Station 2", "type": "Workstation", "ip": "10.0.3.31"},
            {"name": "Nurse Station 3", "type": "Workstation", "ip": "10.0.3.32"},
            {"name": "Admin Workstation 2", "type": "Workstation", "ip": "10.0.3.11"},
            {"name": "Admin Workstation 3", "type": "Workstation", "ip": "10.0.3.12"},
            {"name": "Reception Terminal 1", "type": "Workstation", "ip": "10.0.3.40"},
            {"name": "Reception Terminal 2", "type": "Workstation", "ip": "10.0.3.41"},
        ]
        
        # More attack scenarios
        self.attack_scenarios = [
            'ddos', 'unauthorized_access', 'data_exfiltration',
            'malware_infection', 'brute_force', 'port_scan',
            'sql_injection', 'ransomware', 'insider_threat',
            'mitm_attack', 'dns_tunneling', 'credential_stuffing'
        ]
        
        # Time-based traffic patterns
        self.traffic_profiles = {
            'morning': {'multiplier': 1.5, 'hours': range(6, 12)},
            'afternoon': {'multiplier': 2.0, 'hours': range(12, 18)},
            'evening': {'multiplier': 1.2, 'hours': range(18, 22)},
            'night': {'multiplier': 0.5, 'hours': range(22, 24) or range(0, 6)}
        }
    
    def get_traffic_multiplier(self, timestamp: datetime) -> float:
        """Get traffic multiplier based on time of day"""
        hour = timestamp.hour
        if 6 <= hour < 12:
            return 1.5
        elif 12 <= hour < 18:
            return 2.0
        elif 18 <= hour < 22:
            return 1.2
        else:
            return 0.5
    
    def generate_normal_event(self, timestamp: datetime = None) -> Dict:
        """Generate realistic normal traffic"""
        if timestamp is None:
            timestamp = datetime.now()
        
        source_device = random.choice(self.devices)
        dest_device = random.choice([d for d in self.devices if d != source_device])
        
        multiplier = self.get_traffic_multiplier(timestamp)
        
        # Device-specific traffic patterns
        if source_device['type'] == 'IoMT':
            bytes_sent_base = np.random.normal(3000, 1000)
            packet_count_base = np.random.normal(30, 10)
        elif source_device['type'] == 'Server':
            bytes_sent_base = np.random.normal(10000, 3000)
            packet_count_base = np.random.normal(100, 30)
        else:  # Workstation
            bytes_sent_base = np.random.normal(5000, 2000)
            packet_count_base = np.random.normal(50, 20)
        
        event = {
            'timestamp': timestamp,
            'source_ip': source_device['ip'],
            'destination_ip': dest_device['ip'],
            'port': random.choice([80, 443, 3306, 5432, 8080, 3389, 22]),
            'protocol': random.choice(['TCP', 'UDP', 'HTTP', 'HTTPS', 'SSH']),
            'bytes_sent': int(max(100, bytes_sent_base * multiplier)),
            'bytes_received': int(max(100, np.random.normal(5000, 2000) * multiplier)),
            'packet_count': int(max(5, packet_count_base * multiplier)),
            'device_name': source_device['name'],
            'device_type': source_device['type'],
            'is_anomaly': False,
            'anomaly_score': 0.0,
            'severity': 'normal',
            'details': {'scenario': 'normal_traffic', 'time_profile': self._get_time_profile(timestamp)}
        }
        
        return event
    
    def _get_time_profile(self, timestamp: datetime) -> str:
        """Get time profile name"""
        hour = timestamp.hour
        if 6 <= hour < 12:
            return 'morning'
        elif 12 <= hour < 18:
            return 'afternoon'
        elif 18 <= hour < 22:
            return 'evening'
        else:
            return 'night'
    
    # ========== ATTACK TYPE 1: DDoS ==========
    def generate_ddos_attack(self, timestamp: datetime = None) -> Dict:
        """DDoS attack - High volume flood"""
        if timestamp is None:
            timestamp = datetime.now()
        
        target_device = random.choice([d for d in self.devices if d['type'] == 'Server'])
        attacker_ip = f"203.0.113.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': attacker_ip,
            'destination_ip': target_device['ip'],
            'port': random.choice([80, 443]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(100000, 500000)),
            'bytes_received': int(np.random.uniform(100, 1000)),
            'packet_count': int(np.random.uniform(1000, 5000)),
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.85, 1.0),
            'severity': 'critical',
            'details': {'scenario': 'ddos', 'attack_type': 'DDoS', 'description': 'Distributed Denial of Service attack'}
        }
    
    # ========== ATTACK TYPE 2: Unauthorized Access ==========
    def generate_unauthorized_access(self, timestamp: datetime = None) -> Dict:
        """Unauthorized access attempt"""
        if timestamp is None:
            timestamp = datetime.now()
        
        target_device = random.choice([d for d in self.devices if d['type'] in ['Server', 'Workstation']])
        suspicious_ip = f"192.168.{random.randint(100, 255)}.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': suspicious_ip,
            'destination_ip': target_device['ip'],
            'port': random.choice([22, 3389, 445, 21]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(500, 2000)),
            'bytes_received': int(np.random.uniform(500, 2000)),
            'packet_count': int(np.random.uniform(20, 80)),
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.7, 0.95),
            'severity': 'high',
            'details': {'scenario': 'unauthorized_access', 'attack_type': 'Unauthorized Access'}
        }
    
    # ========== ATTACK TYPE 3: Data Exfiltration ==========
    def generate_data_exfiltration(self, timestamp: datetime = None) -> Dict:
        """Data exfiltration - Large outbound transfer"""
        if timestamp is None:
            timestamp = datetime.now()
        
        source_device = random.choice([d for d in self.devices if d['type'] in ['Server', 'Workstation']])
        external_ip = f"198.51.100.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': source_device['ip'],
            'destination_ip': external_ip,
            'port': random.choice([443, 8080, 9000, 4443]),
            'protocol': 'HTTPS',
            'bytes_sent': int(np.random.uniform(200000, 1000000)),
            'bytes_received': int(np.random.uniform(100, 2000)),
            'packet_count': int(np.random.uniform(500, 2000)),
            'device_name': source_device['name'],
            'device_type': source_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.8, 0.99),
            'severity': 'critical',
            'details': {'scenario': 'data_exfiltration', 'attack_type': 'Data Exfiltration'}
        }
    
    # ========== ATTACK TYPE 4: Malware ==========
    def generate_malware_infection(self, timestamp: datetime = None) -> Dict:
        """Malware C&C communication"""
        if timestamp is None:
            timestamp = datetime.now()
        
        infected_device = random.choice(self.devices)
        c2_server = f"185.220.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': infected_device['ip'],
            'destination_ip': c2_server,
            'port': random.choice([4444, 8888, 1337, 31337, 6667]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(2000, 10000)),
            'bytes_received': int(np.random.uniform(2000, 10000)),
            'packet_count': int(np.random.uniform(50, 200)),
            'device_name': infected_device['name'],
            'device_type': infected_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.85, 0.99),
            'severity': 'critical',
            'details': {'scenario': 'malware_infection', 'attack_type': 'Malware C&C'}
        }
    
    # ========== ATTACK TYPE 5: Brute Force ==========
    def generate_brute_force(self, timestamp: datetime = None) -> Dict:
        """Brute force login attempts"""
        if timestamp is None:
            timestamp = datetime.now()
        
        target_device = random.choice([d for d in self.devices if d['type'] in ['Server', 'Workstation']])
        attacker_ip = f"45.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': attacker_ip,
            'destination_ip': target_device['ip'],
            'port': random.choice([22, 3389, 21, 23]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(300, 1000)),
            'bytes_received': int(np.random.uniform(200, 800)),
            'packet_count': int(np.random.uniform(10, 30)),
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.65, 0.9),
            'severity': 'high',
            'details': {'scenario': 'brute_force', 'attack_type': 'Brute Force'}
        }
    
    # ========== ATTACK TYPE 6: Port Scan ==========
    def generate_port_scan(self, timestamp: datetime = None) -> Dict:
        """Network port scanning"""
        if timestamp is None:
            timestamp = datetime.now()
        
        target_device = random.choice(self.devices)
        scanner_ip = f"172.16.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': scanner_ip,
            'destination_ip': target_device['ip'],
            'port': random.randint(1, 65535),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(50, 200)),
            'bytes_received': int(np.random.uniform(50, 200)),
            'packet_count': int(np.random.uniform(1, 10)),
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.6, 0.85),
            'severity': 'medium',
            'details': {'scenario': 'port_scan', 'attack_type': 'Port Scan'}
        }
    
    # ========== ATTACK TYPE 7: SQL Injection ==========
    def generate_sql_injection(self, timestamp: datetime = None) -> Dict:
        """SQL injection attempt"""
        if timestamp is None:
            timestamp = datetime.now()
        
        target_server = random.choice([d for d in self.devices if d['type'] == 'Server'])
        attacker_ip = f"104.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        return {
            'timestamp': timestamp,
            'source_ip': attacker_ip,
            'destination_ip': target_server['ip'],
            'port': random.choice([80, 443, 8080]),
            'protocol': 'HTTP',
            'bytes_sent': int(np.random.uniform(1000, 5000)),
            'bytes_received': int(np.random.uniform(500, 3000)),
            'packet_count': int(np.random.uniform(30, 100)),
            'device_name': target_server['name'],
            'device_type': target_server['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.75, 0.95),
            'severity': 'high',
            'details': {'scenario': 'sql_injection', 'attack_type': 'SQL Injection'}
        }
    
    # ========== ATTACK TYPE 8: Ransomware ==========
    def generate_ransomware(self, timestamp: datetime = None) -> Dict:
        """Ransomware encryption activity"""
        if timestamp is None:
            timestamp = datetime.now()
        
        infected_device = random.choice(self.devices)
        target_device = random.choice([d for d in self.devices if d != infected_device])
        
        return {
            'timestamp': timestamp,
            'source_ip': infected_device['ip'],
            'destination_ip': target_device['ip'],
            'port': 445,
            'protocol': 'SMB',
            'bytes_sent': int(np.random.uniform(50000, 200000)),
            'bytes_received': int(np.random.uniform(50000, 200000)),
            'packet_count': int(np.random.uniform(200, 800)),
            'device_name': infected_device['name'],
            'device_type': infected_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.9, 1.0),
            'severity': 'critical',
            'details': {'scenario': 'ransomware', 'attack_type': 'Ransomware'}
        }
    
    def generate_event(self, force_anomaly: bool = False, timestamp: datetime = None) -> Dict:
        """Generate a single network event"""
        if timestamp is None:
            timestamp = datetime.now()
        
        if force_anomaly or random.random() < 0.05:
            attack_type = random.choice(self.attack_scenarios[:8])  # Use first 8 scenarios
            
            attack_generators = {
                'ddos': self.generate_ddos_attack,
                'unauthorized_access': self.generate_unauthorized_access,
                'data_exfiltration': self.generate_data_exfiltration,
                'malware_infection': self.generate_malware_infection,
                'brute_force': self.generate_brute_force,
                'port_scan': self.generate_port_scan,
                'sql_injection': self.generate_sql_injection,
                'ransomware': self.generate_ransomware
            }
            
            return attack_generators[attack_type](timestamp)
        else:
            return self.generate_normal_event(timestamp)
    
    def generate_batch(self, count: int = 1000) -> List[Dict]:
        """Generate a large batch of events"""
        events = []
        for _ in range(count):
            events.append(self.generate_event())
        return events
    
    def generate_massive_dataset(self, days: int = 30, events_per_day: int = 10000) -> pd.DataFrame:
        """Generate massive historical dataset for comprehensive training"""
        print(f"\n{'='*60}")
        print(f"🔄 GENERATING MASSIVE TRAINING DATASET")
        print(f"{'='*60}")
        print(f"   Period: {days} days")
        print(f"   Events per day: {events_per_day:,}")
        print(f"   Total events: {days * events_per_day:,}")
        print(f"   Devices: {len(self.devices)}")
        print(f"   Attack scenarios: {len(self.attack_scenarios)}")
        print(f"\n{'='*60}\n")
        
        all_events = []
        start_date = datetime.now() - timedelta(days=days)
        
        total_events = days * events_per_day
        chunk_size = 1000
        
        for day in range(days):
            print(f"   Generating Day {day+1}/{days}...", end='\r')
            current_date = start_date + timedelta(days=day)
            
            for i in range(0, events_per_day, chunk_size):
                chunk_events = min(chunk_size, events_per_day - i)
                
                for _ in range(chunk_events):
                    # Create timestamp distributed throughout the day
                    seconds_offset = random.randint(0, 86400)
                    event_time = current_date + timedelta(seconds=seconds_offset)
                    
                    event = self.generate_event(timestamp=event_time)
                    all_events.append(event)
        
        print(f"\n✓ Generated {len(all_events):,} events successfully!")
        
        df = pd.DataFrame(all_events)
        df = df.sort_values('timestamp').reset_index(drop=True)
        
        # Statistics
        print(f"\n📊 Dataset Statistics:")
        print(f"   Total Events: {len(df):,}")
        print(f"   Normal Traffic: {len(df[df['is_anomaly'] == False]):,}")
        print(f"   Anomalies: {len(df[df['is_anomaly'] == True]):,}")
        print(f"   Anomaly Rate: {len(df[df['is_anomaly'] == True])/len(df)*100:.2f}%")
        print(f"\n{'='*60}\n")
        
        return df

