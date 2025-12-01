"""
Network Traffic Simulator for Healthcare Environment
Generates realistic network traffic with anomalies
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
from typing import Dict, List, Tuple
from config import NETWORK_DEVICES, SIMULATION_CONFIG


class TrafficSimulator:
    def __init__(self):
        self.devices = NETWORK_DEVICES
        self.attack_scenarios = SIMULATION_CONFIG['attack_scenarios']
        self.normal_profile = self._create_normal_profile()
        
    def _create_normal_profile(self) -> Dict:
        """Create normal traffic patterns for baseline"""
        return {
            'bytes_sent_mean': 5000,
            'bytes_sent_std': 2000,
            'bytes_received_mean': 5000,
            'bytes_received_std': 2000,
            'packet_count_mean': 50,
            'packet_count_std': 20,
            'port_range': [80, 443, 3306, 5432, 8080],
            'protocols': ['TCP', 'UDP', 'HTTP', 'HTTPS']
        }
    
    def generate_normal_event(self) -> Dict:
        """Generate a normal network event"""
        source_device = random.choice(self.devices)
        dest_device = random.choice([d for d in self.devices if d != source_device])
        
        event = {
            'timestamp': datetime.now(),
            'source_ip': source_device['ip'],
            'destination_ip': dest_device['ip'],
            'port': random.choice(self.normal_profile['port_range']),
            'protocol': random.choice(self.normal_profile['protocols']),
            'bytes_sent': int(max(0, np.random.normal(
                self.normal_profile['bytes_sent_mean'],
                self.normal_profile['bytes_sent_std']
            ))),
            'bytes_received': int(max(0, np.random.normal(
                self.normal_profile['bytes_received_mean'],
                self.normal_profile['bytes_received_std']
            ))),
            'packet_count': int(max(1, np.random.normal(
                self.normal_profile['packet_count_mean'],
                self.normal_profile['packet_count_std']
            ))),
            'device_name': source_device['name'],
            'device_type': source_device['type'],
            'is_anomaly': False,
            'anomaly_score': 0.0,
            'severity': 'normal',
            'details': {'scenario': 'normal_traffic'}
        }
        
        return event
    
    def generate_ddos_attack(self) -> Dict:
        """Generate DDoS attack pattern"""
        target_device = random.choice([d for d in self.devices if d['type'] == 'Server'])
        attacker_ip = f"203.0.113.{random.randint(1, 255)}"  # External IP
        
        event = {
            'timestamp': datetime.now(),
            'source_ip': attacker_ip,
            'destination_ip': target_device['ip'],
            'port': random.choice([80, 443]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(50000, 200000)),  # High volume
            'bytes_received': int(np.random.uniform(100, 1000)),  # Low response
            'packet_count': int(np.random.uniform(500, 2000)),  # High packet count
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.8, 1.0),
            'severity': 'critical',
            'details': {
                'scenario': 'ddos_attack',
                'attack_type': 'DDoS',
                'description': 'Distributed Denial of Service attack detected'
            }
        }
        
        return event
    
    def generate_unauthorized_access(self) -> Dict:
        """Generate unauthorized access attempt"""
        target_device = random.choice([d for d in self.devices if d['type'] in ['Server', 'Workstation']])
        suspicious_ip = f"192.168.{random.randint(100, 255)}.{random.randint(1, 255)}"
        
        event = {
            'timestamp': datetime.now(),
            'source_ip': suspicious_ip,
            'destination_ip': target_device['ip'],
            'port': random.choice([22, 3389, 445]),  # SSH, RDP, SMB
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(100, 1000)),
            'bytes_received': int(np.random.uniform(100, 1000)),
            'packet_count': int(np.random.uniform(10, 50)),
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.7, 0.95),
            'severity': 'high',
            'details': {
                'scenario': 'unauthorized_access',
                'attack_type': 'Unauthorized Access',
                'description': 'Unauthorized access attempt from unknown IP'
            }
        }
        
        return event
    
    def generate_data_exfiltration(self) -> Dict:
        """Generate data exfiltration pattern"""
        source_device = random.choice([d for d in self.devices if d['type'] == 'Server'])
        external_ip = f"198.51.100.{random.randint(1, 255)}"
        
        event = {
            'timestamp': datetime.now(),
            'source_ip': source_device['ip'],
            'destination_ip': external_ip,
            'port': random.choice([443, 8080, 9000]),
            'protocol': 'HTTPS',
            'bytes_sent': int(np.random.uniform(100000, 500000)),  # Large data transfer
            'bytes_received': int(np.random.uniform(100, 1000)),
            'packet_count': int(np.random.uniform(200, 800)),
            'device_name': source_device['name'],
            'device_type': source_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.75, 0.98),
            'severity': 'critical',
            'details': {
                'scenario': 'data_exfiltration',
                'attack_type': 'Data Exfiltration',
                'description': 'Suspicious large data transfer to external IP'
            }
        }
        
        return event
    
    def generate_malware_infection(self) -> Dict:
        """Generate malware infection pattern"""
        infected_device = random.choice(self.devices)
        c2_server = f"185.220.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        event = {
            'timestamp': datetime.now(),
            'source_ip': infected_device['ip'],
            'destination_ip': c2_server,
            'port': random.choice([4444, 8888, 1337]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(1000, 5000)),
            'bytes_received': int(np.random.uniform(1000, 5000)),
            'packet_count': int(np.random.uniform(20, 100)),
            'device_name': infected_device['name'],
            'device_type': infected_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.8, 0.99),
            'severity': 'critical',
            'details': {
                'scenario': 'malware_infection',
                'attack_type': 'Malware',
                'description': 'Suspicious communication with potential C&C server'
            }
        }
        
        return event
    
    def generate_brute_force(self) -> Dict:
        """Generate brute force attack pattern"""
        target_device = random.choice([d for d in self.devices if d['type'] in ['Server', 'Workstation']])
        attacker_ip = f"45.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        event = {
            'timestamp': datetime.now(),
            'source_ip': attacker_ip,
            'destination_ip': target_device['ip'],
            'port': random.choice([22, 3389, 21]),
            'protocol': 'TCP',
            'bytes_sent': int(np.random.uniform(200, 800)),
            'bytes_received': int(np.random.uniform(100, 500)),
            'packet_count': int(np.random.uniform(5, 20)),
            'device_name': target_device['name'],
            'device_type': target_device['type'],
            'is_anomaly': True,
            'anomaly_score': np.random.uniform(0.65, 0.9),
            'severity': 'high',
            'details': {
                'scenario': 'brute_force',
                'attack_type': 'Brute Force',
                'description': 'Multiple login attempts detected'
            }
        }
        
        return event
    
    def generate_event(self, force_anomaly: bool = False) -> Dict:
        """Generate a single network event (normal or anomalous)"""
        if force_anomaly or random.random() < SIMULATION_CONFIG['anomaly_injection_rate']:
            # Generate anomalous event
            attack_type = random.choice(self.attack_scenarios)
            
            attack_generators = {
                'ddos': self.generate_ddos_attack,
                'unauthorized_access': self.generate_unauthorized_access,
                'data_exfiltration': self.generate_data_exfiltration,
                'malware_infection': self.generate_malware_infection,
                'brute_force': self.generate_brute_force
            }
            
            return attack_generators[attack_type]()
        else:
            # Generate normal event
            return self.generate_normal_event()
    
    def generate_batch(self, count: int = 100, anomaly_rate: float = None) -> List[Dict]:
        """Generate a batch of events"""
        if anomaly_rate is None:
            anomaly_rate = SIMULATION_CONFIG['anomaly_injection_rate']
        
        events = []
        for _ in range(count):
            force_anomaly = random.random() < anomaly_rate
            events.append(self.generate_event(force_anomaly=force_anomaly))
        
        return events
    
    def generate_historical_data(self, days: int = 7, events_per_day: int = 1000) -> pd.DataFrame:
        """Generate historical data for model training"""
        all_events = []
        start_date = datetime.now() - timedelta(days=days)
        
        for day in range(days):
            current_date = start_date + timedelta(days=day)
            for _ in range(events_per_day):
                event = self.generate_event()
                event['timestamp'] = current_date + timedelta(
                    seconds=random.randint(0, 86400)
                )
                all_events.append(event)
        
        df = pd.DataFrame(all_events)
        return df.sort_values('timestamp').reset_index(drop=True)

