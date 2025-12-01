"""
Automated Response Engine
Takes defensive actions based on detected threats
"""
from datetime import datetime
from typing import Dict, List
import json
from config import RESPONSE_ACTIONS, SEVERITY_THRESHOLDS


class AutomatedResponseEngine:
    def __init__(self, database=None):
        self.database = database
        self.action_handlers = {
            'log': self._action_log,
            'alert': self._action_alert,
            'notify_admin': self._action_notify_admin,
            'isolate_device': self._action_isolate_device,
            'block_ip': self._action_block_ip,
            'modify_permissions': self._action_modify_permissions,
            'quarantine': self._action_quarantine
        }
        self.response_history = []
        self.isolated_devices = set()
        self.blocked_ips = set()
    
    def determine_actions(self, anomaly: Dict) -> List[str]:
        """
        Determine which actions to take based on anomaly severity
        """
        severity = anomaly.get('severity', 'low')
        actions = RESPONSE_ACTIONS.get(severity, ['log'])
        
        # Additional context-based actions
        if 'data_exfiltration' in str(anomaly.get('details', {})):
            actions.append('quarantine')
        
        if 'brute_force' in str(anomaly.get('details', {})):
            actions.append('block_ip')
        
        # Remove duplicates while preserving order
        seen = set()
        unique_actions = []
        for action in actions:
            if action not in seen:
                seen.add(action)
                unique_actions.append(action)
        
        return unique_actions
    
    def execute_response(self, anomaly: Dict, event: Dict) -> List[Dict]:
        """
        Execute automated response actions
        """
        actions = self.determine_actions(anomaly)
        responses = []
        
        for action in actions:
            if action in self.action_handlers:
                try:
                    response = self.action_handlers[action](anomaly, event)
                    responses.append(response)
                    
                    # Log response to database
                    if self.database:
                        self.database.log_response(response)
                    
                    # Add to history
                    self.response_history.append(response)
                    
                except Exception as e:
                    responses.append({
                        'timestamp': datetime.now(),
                        'anomaly_id': anomaly.get('id'),
                        'action_type': action,
                        'target': event.get('source_ip'),
                        'status': 'failed',
                        'details': {'error': str(e)}
                    })
        
        return responses
    
    def _action_log(self, anomaly: Dict, event: Dict) -> Dict:
        """Log the anomaly"""
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'log',
            'target': event.get('source_ip'),
            'status': 'success',
            'details': {
                'message': f"Logged anomaly with severity {anomaly.get('severity')}",
                'event_details': event
            }
        }
    
    def _action_alert(self, anomaly: Dict, event: Dict) -> Dict:
        """Generate alert"""
        alert_message = f"""
        🚨 SECURITY ALERT
        Severity: {anomaly.get('severity', 'unknown').upper()}
        Source: {event.get('source_ip')}
        Device: {event.get('device_name')}
        Threat: {anomaly.get('model_predictions', {}).get('isolation_forest', {}).get('is_anomaly', False)}
        Anomaly Score: {anomaly.get('anomaly_score', 0):.2f}
        """
        
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'alert',
            'target': event.get('source_ip'),
            'status': 'success',
            'details': {
                'alert_message': alert_message.strip(),
                'severity': anomaly.get('severity')
            }
        }
    
    def _action_notify_admin(self, anomaly: Dict, event: Dict) -> Dict:
        """Notify system administrator"""
        notification = {
            'recipient': 'admin@curehealthcare.com',
            'subject': f"Security Alert: {anomaly.get('severity', 'Unknown')} Severity Anomaly Detected",
            'body': f"""
            An anomaly has been detected in the healthcare network:
            
            Time: {datetime.now()}
            Severity: {anomaly.get('severity', 'unknown').upper()}
            Source IP: {event.get('source_ip')}
            Destination IP: {event.get('destination_ip')}
            Device: {event.get('device_name')} ({event.get('device_type')})
            Anomaly Score: {anomaly.get('anomaly_score', 0):.2f}
            
            Automated actions have been taken.
            Please review the security dashboard for more details.
            """
        }
        
        # In production, this would send actual email/SMS/Slack notification
        
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'notify_admin',
            'target': event.get('source_ip'),
            'status': 'success',
            'details': {
                'notification': notification,
                'delivery_method': 'email'
            }
        }
    
    def _action_isolate_device(self, anomaly: Dict, event: Dict) -> Dict:
        """Isolate compromised device from network"""
        device_ip = event.get('source_ip')
        device_name = event.get('device_name')
        
        # In production, this would:
        # 1. Update firewall rules (AWS Security Groups)
        # 2. Disable network port
        # 3. Update VLAN configuration
        # 4. Send commands to network controller
        
        self.isolated_devices.add(device_ip)
        
        isolation_details = {
            'device_ip': device_ip,
            'device_name': device_name,
            'isolation_method': 'virtual_network_segmentation',
            'firewall_rules_updated': True,
            'vlan_modified': True,
            'timestamp': datetime.now().isoformat()
        }
        
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'isolate_device',
            'target': device_ip,
            'status': 'success',
            'details': isolation_details
        }
    
    def _action_block_ip(self, anomaly: Dict, event: Dict) -> Dict:
        """Block malicious IP address"""
        source_ip = event.get('source_ip')
        
        # In production, this would:
        # 1. Update AWS WAF rules
        # 2. Update firewall ACLs
        # 3. Update IPS/IDS rules
        # 4. Add to blocklist
        
        self.blocked_ips.add(source_ip)
        
        block_details = {
            'blocked_ip': source_ip,
            'block_method': 'firewall_acl',
            'waf_updated': True,
            'ips_updated': True,
            'duration': 'permanent',
            'timestamp': datetime.now().isoformat()
        }
        
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'block_ip',
            'target': source_ip,
            'status': 'success',
            'details': block_details
        }
    
    def _action_modify_permissions(self, anomaly: Dict, event: Dict) -> Dict:
        """Modify access permissions for affected resources"""
        device_name = event.get('device_name')
        
        # In production, this would:
        # 1. Update AWS IAM policies
        # 2. Revoke access tokens
        # 3. Force re-authentication
        # 4. Update access control lists
        
        permission_changes = {
            'device': device_name,
            'actions_taken': [
                'Revoked current access tokens',
                'Updated IAM policy to deny access',
                'Required re-authentication',
                'Enabled MFA requirement'
            ],
            'timestamp': datetime.now().isoformat()
        }
        
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'modify_permissions',
            'target': event.get('source_ip'),
            'status': 'success',
            'details': permission_changes
        }
    
    def _action_quarantine(self, anomaly: Dict, event: Dict) -> Dict:
        """Quarantine suspicious files or processes"""
        device_name = event.get('device_name')
        
        # In production, this would:
        # 1. Isolate suspicious files
        # 2. Terminate malicious processes
        # 3. Create forensic snapshots
        # 4. Trigger malware scan
        
        quarantine_details = {
            'device': device_name,
            'quarantine_location': '/quarantine/suspicious/',
            'actions_taken': [
                'Suspended suspicious processes',
                'Moved files to quarantine',
                'Created forensic snapshot',
                'Initiated malware scan'
            ],
            'files_quarantined': 0,  # Would be actual count
            'timestamp': datetime.now().isoformat()
        }
        
        return {
            'timestamp': datetime.now(),
            'anomaly_id': anomaly.get('id'),
            'action_type': 'quarantine',
            'target': event.get('source_ip'),
            'status': 'success',
            'details': quarantine_details
        }
    
    def get_response_statistics(self) -> Dict:
        """Get statistics about automated responses"""
        if not self.response_history:
            return {
                'total_responses': 0,
                'responses_by_type': {},
                'success_rate': 0,
                'active_isolations': 0,
                'blocked_ips': 0
            }
        
        stats = {
            'total_responses': len(self.response_history),
            'responses_by_type': {},
            'success_rate': 0,
            'active_isolations': len(self.isolated_devices),
            'blocked_ips': len(self.blocked_ips)
        }
        
        successful = 0
        for response in self.response_history:
            action_type = response['action_type']
            stats['responses_by_type'][action_type] = stats['responses_by_type'].get(action_type, 0) + 1
            
            if response['status'] == 'success':
                successful += 1
        
        stats['success_rate'] = (successful / len(self.response_history)) * 100
        
        return stats
    
    def unblock_ip(self, ip_address: str) -> bool:
        """Manually unblock an IP address"""
        if ip_address in self.blocked_ips:
            self.blocked_ips.remove(ip_address)
            return True
        return False
    
    def unisolate_device(self, device_ip: str) -> bool:
        """Manually restore device network access"""
        if device_ip in self.isolated_devices:
            self.isolated_devices.remove(device_ip)
            return True
        return False
    
    def get_recent_responses(self, limit: int = 10) -> List[Dict]:
        """Get recent response actions"""
        return self.response_history[-limit:]

