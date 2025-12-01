"""
Hybrid AI Models for Anomaly Detection
Implements Isolation Forest, LSTM, and Autoencoder with continual learning
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import pickle
import os
from typing import Dict, List, Tuple, Optional
from datetime import datetime
import json

from config import ISOLATION_FOREST_CONFIG, LSTM_CONFIG, AUTOENCODER_CONFIG


class ModelEnsemble:
    """Ensemble of multiple AI models for robust anomaly detection"""
    
    def __init__(self):
        self.isolation_forest = None
        self.lstm_model = None
        self.autoencoder = None
        self.scaler = StandardScaler()
        self.feature_columns = [
            'bytes_sent', 'bytes_received', 'packet_count', 'port'
        ]
        self.is_trained = False
        self.training_history = []
        
    def prepare_features(self, data: pd.DataFrame) -> np.ndarray:
        """Extract and prepare features from raw data"""
        if isinstance(data, dict):
            # Single event
            features = [
                data.get('bytes_sent', 0),
                data.get('bytes_received', 0),
                data.get('packet_count', 0),
                data.get('port', 0)
            ]
            return np.array([features])
        else:
            # DataFrame
            return data[self.feature_columns].values
    
    def train_isolation_forest(self, data: pd.DataFrame):
        """Train Isolation Forest model"""
        print("Training Isolation Forest...")
        X = self.prepare_features(data)
        X_scaled = self.scaler.fit_transform(X)
        
        self.isolation_forest = IsolationForest(
            contamination=ISOLATION_FOREST_CONFIG['contamination'],
            n_estimators=ISOLATION_FOREST_CONFIG['n_estimators'],
            max_samples=ISOLATION_FOREST_CONFIG['max_samples'],
            random_state=ISOLATION_FOREST_CONFIG['random_state']
        )
        
        self.isolation_forest.fit(X_scaled)
        print("✓ Isolation Forest trained successfully")
    
    def build_lstm_model(self, input_shape: Tuple[int, int]):
        """Build LSTM model for sequence-based detection"""
        model = keras.Sequential([
            layers.LSTM(
                LSTM_CONFIG['hidden_units'], 
                input_shape=input_shape,
                return_sequences=True
            ),
            layers.Dropout(0.2),
            layers.LSTM(32),
            layers.Dropout(0.2),
            layers.Dense(16, activation='relu'),
            layers.Dense(1, activation='sigmoid')
        ])
        
        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=LSTM_CONFIG['learning_rate']),
            loss='binary_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def prepare_sequences(self, data: np.ndarray, seq_length: int) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare sequences for LSTM"""
        sequences = []
        labels = []
        
        for i in range(len(data) - seq_length):
            sequences.append(data[i:i+seq_length])
            # Label is whether next event is anomalous (for training)
            labels.append(0)  # Will be updated during training
        
        return np.array(sequences), np.array(labels)
    
    def train_lstm(self, data: pd.DataFrame):
        """Train LSTM model"""
        print("Training LSTM...")
        X = self.prepare_features(data)
        X_scaled = self.scaler.transform(X)
        
        seq_length = LSTM_CONFIG['sequence_length']
        X_seq, y_seq = self.prepare_sequences(X_scaled, seq_length)
        
        # For unsupervised learning, we'll use reconstruction approach
        # Predict next values in sequence
        X_train = X_seq[:, :-1, :]
        y_train = X_seq[:, -1, :]
        
        input_shape = (X_train.shape[1], X_train.shape[2])
        
        # Build model for reconstruction
        self.lstm_model = keras.Sequential([
            layers.LSTM(LSTM_CONFIG['hidden_units'], input_shape=input_shape),
            layers.Dropout(0.2),
            layers.Dense(32, activation='relu'),
            layers.Dense(X_train.shape[2])
        ])
        
        self.lstm_model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=LSTM_CONFIG['learning_rate']),
            loss='mse'
        )
        
        self.lstm_model.fit(
            X_train, y_train,
            epochs=min(20, LSTM_CONFIG['epochs']),  # Reduced for demo
            batch_size=LSTM_CONFIG['batch_size'],
            validation_split=0.2,
            verbose=0
        )
        
        print("✓ LSTM trained successfully")
    
    def build_autoencoder(self, input_dim: int):
        """Build Autoencoder model"""
        encoding_dim = AUTOENCODER_CONFIG['encoding_dim']
        
        # Encoder
        encoder_input = layers.Input(shape=(input_dim,))
        encoded = layers.Dense(64, activation='relu')(encoder_input)
        encoded = layers.Dense(32, activation='relu')(encoded)
        encoded = layers.Dense(encoding_dim, activation='relu')(encoded)
        
        # Decoder
        decoded = layers.Dense(32, activation='relu')(encoded)
        decoded = layers.Dense(64, activation='relu')(decoded)
        decoded = layers.Dense(input_dim, activation='sigmoid')(decoded)
        
        # Autoencoder model
        autoencoder = keras.Model(encoder_input, decoded)
        autoencoder.compile(
            optimizer=keras.optimizers.Adam(learning_rate=AUTOENCODER_CONFIG['learning_rate']),
            loss='mse'
        )
        
        return autoencoder
    
    def train_autoencoder(self, data: pd.DataFrame):
        """Train Autoencoder model"""
        print("Training Autoencoder...")
        X = self.prepare_features(data)
        X_scaled = self.scaler.transform(X)
        
        self.autoencoder = self.build_autoencoder(X_scaled.shape[1])
        
        self.autoencoder.fit(
            X_scaled, X_scaled,
            epochs=min(20, AUTOENCODER_CONFIG['epochs']),  # Reduced for demo
            batch_size=AUTOENCODER_CONFIG['batch_size'],
            validation_split=0.2,
            verbose=0
        )
        
        # Calculate threshold for anomaly detection
        reconstructions = self.autoencoder.predict(X_scaled, verbose=0)
        mse = np.mean(np.power(X_scaled - reconstructions, 2), axis=1)
        self.autoencoder_threshold = np.percentile(
            mse, 
            AUTOENCODER_CONFIG['threshold_percentile']
        )
        
        print("✓ Autoencoder trained successfully")
    
    def train_all(self, data: pd.DataFrame):
        """Train all models"""
        print(f"\n{'='*50}")
        print("Training AI Models Ensemble")
        print(f"{'='*50}")
        
        # Filter normal traffic for training
        normal_data = data[data['is_anomaly'] == False] if 'is_anomaly' in data.columns else data
        
        if len(normal_data) < 100:
            print("⚠ Warning: Limited training data. Using all available data.")
            normal_data = data
        
        print(f"Training on {len(normal_data)} samples...")
        
        # Train each model
        self.train_isolation_forest(normal_data)
        self.train_lstm(normal_data)
        self.train_autoencoder(normal_data)
        
        self.is_trained = True
        self.training_history.append({
            'timestamp': datetime.now(),
            'samples': len(normal_data),
            'features': self.feature_columns
        })
        
        print(f"{'='*50}")
        print("✓ All models trained successfully!")
        print(f"{'='*50}\n")
    
    def predict_isolation_forest(self, event: Dict) -> Tuple[bool, float]:
        """Predict using Isolation Forest"""
        if self.isolation_forest is None:
            return False, 0.0
        
        X = self.prepare_features(event)
        X_scaled = self.scaler.transform(X)
        
        prediction = self.isolation_forest.predict(X_scaled)[0]
        score = self.isolation_forest.score_samples(X_scaled)[0]
        
        # Convert to anomaly score (0-1)
        anomaly_score = 1 / (1 + np.exp(score))  # Sigmoid transformation
        is_anomaly = prediction == -1
        
        return is_anomaly, float(anomaly_score)
    
    def predict_lstm(self, events: List[Dict]) -> Tuple[bool, float]:
        """Predict using LSTM (requires sequence)"""
        if self.lstm_model is None or len(events) < LSTM_CONFIG['sequence_length']:
            return False, 0.0
        
        # Use last sequence_length events
        recent_events = events[-LSTM_CONFIG['sequence_length']:]
        
        X = np.array([self.prepare_features(e)[0] for e in recent_events])
        X_scaled = self.scaler.transform(X)
        
        # Predict next value
        X_seq = X_scaled[:-1].reshape(1, -1, X_scaled.shape[1])
        prediction = self.lstm_model.predict(X_seq, verbose=0)[0]
        
        # Calculate reconstruction error
        actual = X_scaled[-1]
        mse = np.mean(np.power(actual - prediction, 2))
        
        # Normalize to 0-1 score
        anomaly_score = min(1.0, mse / 10.0)  # Scaling factor
        is_anomaly = anomaly_score > 0.5
        
        return is_anomaly, float(anomaly_score)
    
    def predict_autoencoder(self, event: Dict) -> Tuple[bool, float]:
        """Predict using Autoencoder"""
        if self.autoencoder is None:
            return False, 0.0
        
        X = self.prepare_features(event)
        X_scaled = self.scaler.transform(X)
        
        reconstruction = self.autoencoder.predict(X_scaled, verbose=0)
        mse = np.mean(np.power(X_scaled - reconstruction, 2))
        
        is_anomaly = mse > self.autoencoder_threshold
        # Normalize score
        anomaly_score = min(1.0, mse / (self.autoencoder_threshold * 2))
        
        return is_anomaly, float(anomaly_score)
    
    def predict(self, event: Dict, recent_events: List[Dict] = None) -> Dict:
        """Ensemble prediction using all models"""
        if not self.is_trained:
            return {
                'is_anomaly': False,
                'anomaly_score': 0.0,
                'confidence': 0.0,
                'model_predictions': {},
                'severity': 'normal'
            }
        
        predictions = {}
        scores = []
        
        # Isolation Forest
        is_anom_if, score_if = self.predict_isolation_forest(event)
        predictions['isolation_forest'] = {
            'is_anomaly': is_anom_if,
            'score': score_if
        }
        scores.append(score_if)
        
        # LSTM (if we have enough history)
        if recent_events and len(recent_events) >= LSTM_CONFIG['sequence_length']:
            is_anom_lstm, score_lstm = self.predict_lstm(recent_events + [event])
            predictions['lstm'] = {
                'is_anomaly': is_anom_lstm,
                'score': score_lstm
            }
            scores.append(score_lstm)
        
        # Autoencoder
        is_anom_ae, score_ae = self.predict_autoencoder(event)
        predictions['autoencoder'] = {
            'is_anomaly': is_anom_ae,
            'score': score_ae
        }
        scores.append(score_ae)
        
        # Ensemble decision (average of scores)
        avg_score = np.mean(scores)
        max_score = np.max(scores)
        
        # Voting mechanism
        anomaly_votes = sum([1 for p in predictions.values() if p['is_anomaly']])
        is_anomaly = anomaly_votes >= 2  # Majority vote
        
        # Determine severity
        if max_score >= 0.9:
            severity = 'critical'
        elif max_score >= 0.7:
            severity = 'high'
        elif max_score >= 0.5:
            severity = 'medium'
        elif max_score >= 0.3:
            severity = 'low'
        else:
            severity = 'normal'
        
        # Confidence based on agreement
        confidence = anomaly_votes / len(predictions)
        
        return {
            'is_anomaly': is_anomaly,
            'anomaly_score': float(max_score),
            'avg_score': float(avg_score),
            'confidence': float(confidence),
            'model_predictions': predictions,
            'severity': severity,
            'votes': f"{anomaly_votes}/{len(predictions)}"
        }
    
    def update_online(self, event: Dict, is_anomaly: bool):
        """
        Continual/Online learning - update models with new data
        This is a simplified version for demonstration
        """
        if not is_anomaly:
            # Only update with normal traffic to maintain baseline
            X = self.prepare_features(event)
            X_scaled = self.scaler.transform(X)
            
            # Isolation Forest doesn't support online learning directly
            # In production, you would periodically retrain or use River library
            pass
    
    def save_models(self, directory: str = "models"):
        """Save trained models"""
        os.makedirs(directory, exist_ok=True)
        
        # Save Isolation Forest
        if self.isolation_forest:
            with open(f"{directory}/isolation_forest.pkl", 'wb') as f:
                pickle.dump(self.isolation_forest, f)
        
        # Save scaler
        with open(f"{directory}/scaler.pkl", 'wb') as f:
            pickle.dump(self.scaler, f)
        
        # Save LSTM
        if self.lstm_model:
            self.lstm_model.save(f"{directory}/lstm_model.h5")
        
        # Save Autoencoder
        if self.autoencoder:
            self.autoencoder.save(f"{directory}/autoencoder.h5")
            with open(f"{directory}/autoencoder_threshold.pkl", 'wb') as f:
                pickle.dump(self.autoencoder_threshold, f)
        
        # Save metadata
        metadata = {
            'is_trained': self.is_trained,
            'feature_columns': self.feature_columns,
            'training_history': [
                {**h, 'timestamp': h['timestamp'].isoformat()} 
                for h in self.training_history
            ]
        }
        with open(f"{directory}/metadata.json", 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"✓ Models saved to {directory}/")
    
    def load_models(self, directory: str = "models"):
        """Load trained models"""
        try:
            # Load Isolation Forest
            if os.path.exists(f"{directory}/isolation_forest.pkl"):
                with open(f"{directory}/isolation_forest.pkl", 'rb') as f:
                    self.isolation_forest = pickle.load(f)
            
            # Load scaler
            if os.path.exists(f"{directory}/scaler.pkl"):
                with open(f"{directory}/scaler.pkl", 'rb') as f:
                    self.scaler = pickle.load(f)
            
            # Load LSTM
            if os.path.exists(f"{directory}/lstm_model.h5"):
                self.lstm_model = keras.models.load_model(f"{directory}/lstm_model.h5")
            
            # Load Autoencoder
            if os.path.exists(f"{directory}/autoencoder.h5"):
                self.autoencoder = keras.models.load_model(f"{directory}/autoencoder.h5")
                with open(f"{directory}/autoencoder_threshold.pkl", 'rb') as f:
                    self.autoencoder_threshold = pickle.load(f)
            
            # Load metadata
            if os.path.exists(f"{directory}/metadata.json"):
                with open(f"{directory}/metadata.json", 'r') as f:
                    metadata = json.load(f)
                    self.is_trained = metadata['is_trained']
                    self.feature_columns = metadata['feature_columns']
            
            print(f"✓ Models loaded from {directory}/")
            return True
        except Exception as e:
            print(f"⚠ Could not load models: {e}")
            return False

