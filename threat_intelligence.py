"""
Threat Intelligence Integration Module
Integrates with external threat feeds (AlienVault OTX, AbuseIPDB, etc.)
"""
import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json
from config import THREAT_INTEL_SOURCES


class ThreatIntelligence:
    def __init__(self):
        self.sources = THREAT_INTEL_SOURCES
        self.cache = {}  # Simple cache to avoid repeated API calls
        self.cache_ttl = 3600  # 1 hour cache
        
        # Simulated threat database for demo purposes
        self.known_malicious_ips = self._init_demo_threats()
    
    def _init_demo_threats(self) -> Dict:
        """Initialize demo threat database"""
        return {
            # Known malicious IP ranges
            '203.0.113.0/24': {
                'type': 'DDoS Botnet',
                'severity': 'critical',
                'confidence': 0.95,
                'source': 'Demo Database'
            },
            '198.51.100.0/24': {
                'type': 'Data Exfiltration',
                'severity': 'high',
                'confidence': 0.90,
                'source': 'Demo Database'
            },
            '185.220.0.0/16': {
                'type': 'C&C Server',
                'severity': 'critical',
                'confidence': 0.98,
                'source': 'Demo Database'
            },
            '45.0.0.0/8': {
                'type': 'Brute Force Scanner',
                'severity': 'medium',
                'confidence': 0.75,
                'source': 'Demo Database'
            }
        }
    
    def check_ip_reputation(self, ip_address: str) -> Dict:
        """
        Check IP reputation across threat intelligence sources
        """
        # Check cache first
        if ip_address in self.cache:
            cache_entry = self.cache[ip_address]
            if datetime.now() - cache_entry['timestamp'] < timedelta(seconds=self.cache_ttl):
                return cache_entry['data']
        
        result = {
            'ip_address': ip_address,
            'is_malicious': False,
            'threat_type': None,
            'severity': 'none',
            'confidence': 0.0,
            'sources': [],
            'details': {}
        }
        
        # Check against demo threat database
        threat_info = self._check_demo_database(ip_address)
        if threat_info:
            result['is_malicious'] = True
            result['threat_type'] = threat_info['type']
            result['severity'] = threat_info['severity']
            result['confidence'] = threat_info['confidence']
            result['sources'].append(threat_info['source'])
            result['details']['demo_db'] = threat_info
        
        # In production, you would call real APIs here
        # result = self._check_alienvault(ip_address, result)
        # result = self._check_abuseipdb(ip_address, result)
        
        # Cache the result
        self.cache[ip_address] = {
            'timestamp': datetime.now(),
            'data': result
        }
        
        return result
    
    def _check_demo_database(self, ip_address: str) -> Optional[Dict]:
        """Check against demo threat database"""
        # Simple IP range matching for demo
        ip_parts = ip_address.split('.')
        
        for ip_range, threat_info in self.known_malicious_ips.items():
            range_parts = ip_range.split('/')[0].split('.')
            
            # Simple prefix matching
            match = True
            for i, part in enumerate(range_parts):
                if part != ip_parts[i]:
                    match = False
                    break
            
            if match:
                return threat_info
        
        return None
    
    def _check_alienvault(self, ip_address: str, result: Dict) -> Dict:
        """
        Check AlienVault OTX (Open Threat Exchange)
        Note: Requires API key for production use
        """
        if not self.sources['alienvault']['enabled']:
            return result
        
        try:
            # This is a demo - in production, use real API
            api_key = self.sources['alienvault']['api_key']
            if api_key == "demo_key":
                return result
            
            url = f"{self.sources['alienvault']['url']}/IPv4/{ip_address}/general"
            headers = {'X-OTX-API-KEY': api_key}
            
            response = requests.get(url, headers=headers, timeout=5)
            if response.status_code == 200:
                data = response.json()
                
                if data.get('pulse_info', {}).get('count', 0) > 0:
                    result['is_malicious'] = True
                    result['sources'].append('AlienVault OTX')
                    result['details']['alienvault'] = data
                    
                    # Update severity based on pulses
                    pulse_count = data['pulse_info']['count']
                    if pulse_count > 10:
                        result['severity'] = 'critical'
                    elif pulse_count > 5:
                        result['severity'] = 'high'
                    else:
                        result['severity'] = 'medium'
        
        except Exception as e:
            print(f"AlienVault API error: {e}")
        
        return result
    
    def _check_abuseipdb(self, ip_address: str, result: Dict) -> Dict:
        """
        Check AbuseIPDB
        Note: Requires API key for production use
        """
        if not self.sources['abuseipdb']['enabled']:
            return result
        
        try:
            api_key = self.sources['abuseipdb']['api_key']
            if api_key == "demo_key":
                return result
            
            url = self.sources['abuseipdb']['url']
            headers = {
                'Key': api_key,
                'Accept': 'application/json'
            }
            params = {
                'ipAddress': ip_address,
                'maxAgeInDays': 90
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                
                if data.get('data', {}).get('abuseConfidenceScore', 0) > 50:
                    result['is_malicious'] = True
                    result['sources'].append('AbuseIPDB')
                    result['details']['abuseipdb'] = data
                    
                    confidence_score = data['data']['abuseConfidenceScore']
                    if confidence_score > 90:
                        result['severity'] = 'critical'
                    elif confidence_score > 75:
                        result['severity'] = 'high'
                    elif confidence_score > 50:
                        result['severity'] = 'medium'
        
        except Exception as e:
            print(f"AbuseIPDB API error: {e}")
        
        return result
    
    def enrich_event(self, event: Dict) -> Dict:
        """
        Enrich a network event with threat intelligence
        """
        enriched = event.copy()
        
        # Check source IP
        source_intel = self.check_ip_reputation(event['source_ip'])
        enriched['source_threat_intel'] = source_intel
        
        # Check destination IP if it's external
        dest_ip = event['destination_ip']
        if not dest_ip.startswith('10.') and not dest_ip.startswith('192.168.'):
            dest_intel = self.check_ip_reputation(dest_ip)
            enriched['dest_threat_intel'] = dest_intel
            
            # Escalate if destination is malicious
            if dest_intel['is_malicious']:
                enriched['is_anomaly'] = True
                enriched['severity'] = dest_intel['severity']
                enriched['anomaly_score'] = max(
                    enriched.get('anomaly_score', 0),
                    dest_intel['confidence']
                )
        
        # Escalate if source is malicious
        if source_intel['is_malicious']:
            enriched['is_anomaly'] = True
            enriched['severity'] = source_intel['severity']
            enriched['anomaly_score'] = max(
                enriched.get('anomaly_score', 0),
                source_intel['confidence']
            )
            
            # Add threat context to details
            if 'details' not in enriched:
                enriched['details'] = {}
            enriched['details']['threat_intelligence'] = {
                'source_threats': source_intel,
                'detection_method': 'Threat Intelligence'
            }
        
        return enriched
    
    def get_threat_statistics(self) -> Dict:
        """Get statistics about detected threats"""
        stats = {
            'total_ips_checked': len(self.cache),
            'malicious_ips_found': sum(
                1 for entry in self.cache.values() 
                if entry['data']['is_malicious']
            ),
            'threat_types': {},
            'severity_distribution': {}
        }
        
        for entry in self.cache.values():
            data = entry['data']
            if data['is_malicious']:
                # Count threat types
                threat_type = data['threat_type'] or 'Unknown'
                stats['threat_types'][threat_type] = stats['threat_types'].get(threat_type, 0) + 1
                
                # Count severity
                severity = data['severity']
                stats['severity_distribution'][severity] = stats['severity_distribution'].get(severity, 0) + 1
        
        return stats
    
    def get_ioc_feed(self) -> List[Dict]:
        """
        Get Indicators of Compromise (IoC) feed
        In production, this would fetch from external sources
        """
        iocs = []
        
        for ip_range, info in self.known_malicious_ips.items():
            iocs.append({
                'indicator': ip_range,
                'type': 'ip_range',
                'threat_type': info['type'],
                'severity': info['severity'],
                'confidence': info['confidence'],
                'source': info['source'],
                'timestamp': datetime.now().isoformat()
            })
        
        return iocs
    
    def clear_cache(self):
        """Clear the cache"""
        self.cache = {}

