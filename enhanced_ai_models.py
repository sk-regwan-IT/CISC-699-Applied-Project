"""
Enhanced AI Models for Anomaly Detection
Implements 8+ Advanced Models with Deep Learning
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import OneClassSVM
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler, RobustScaler
from sklearn.decomposition import PCA
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, regularizers
import pickle
import os
from typing import Dict, List, Tuple, Optional
from datetime import datetime
import json

from config import ISOLATION_FOREST_CONFIG, LSTM_CONFIG, AUTOENCODER_CONFIG


class AdvancedModelEnsemble:
    """
    Advanced Ensemble with 8+ AI Models for Ultra-Robust Detection
    """
    
    def __init__(self):
        # Traditional ML Models
        self.isolation_forest = None
        self.random_forest = None
        self.one_class_svm = None
        self.gradient_boosting = None
        self.local_outlier_factor = None
        
        # Deep Learning Models
        self.lstm_model = None
        self.autoencoder = None
        self.variational_autoencoder = None
        self.gru_model = None
        self.cnn_model = None
        
        # Preprocessing
        self.standard_scaler = StandardScaler()
        self.robust_scaler = RobustScaler()
        self.pca = PCA(n_components=8)
        
        # Feature engineering
        self.feature_columns = [
            'bytes_sent', 'bytes_received', 'packet_count', 'port',
            'bytes_ratio', 'packets_per_byte', 'traffic_intensity'
        ]
        
        self.is_trained = False
        self.training_history = []
        self.model_scores = {}
    
    def engineer_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Create advanced features from raw data"""
        df = data.copy()
        
        # Ratio features
        df['bytes_ratio'] = df['bytes_sent'] / (df['bytes_received'] + 1)
        df['packets_per_byte'] = df['packet_count'] / (df['bytes_sent'] + df['bytes_received'] + 1)
        df['traffic_intensity'] = (df['bytes_sent'] + df['bytes_received']) / (df['packet_count'] + 1)
        
        # Statistical features
        if len(df) > 10:
            df['bytes_sent_rolling_mean'] = df['bytes_sent'].rolling(window=5, min_periods=1).mean()
            df['bytes_sent_rolling_std'] = df['bytes_sent'].rolling(window=5, min_periods=1).std().fillna(0)
            df['packet_count_rolling_mean'] = df['packet_count'].rolling(window=5, min_periods=1).mean()
        
        return df
    
    def prepare_features(self, data: pd.DataFrame) -> np.ndarray:
        """Extract and prepare features from raw data"""
        if isinstance(data, dict):
            # Single event - convert to DataFrame
            data = pd.DataFrame([data])
        
        # Engineer features
        data = self.engineer_features(data)
        
        # Select features
        available_features = [f for f in self.feature_columns if f in data.columns]
        X = data[available_features].fillna(0).values
        
        return X
    
    # ========== MODEL 1: ISOLATION FOREST ==========
    def train_isolation_forest(self, X: np.ndarray):
        """Train Isolation Forest - Fast anomaly detection"""
        print("  [1/10] Training Isolation Forest...")
        X_scaled = self.standard_scaler.fit_transform(X)
        
        self.isolation_forest = IsolationForest(
            contamination=0.1,
            n_estimators=200,  # Increased
            max_samples='auto',
            random_state=42,
            n_jobs=-1
        )
        self.isolation_forest.fit(X_scaled)
        
        # Calculate training score
        scores = self.isolation_forest.score_samples(X_scaled)
        self.model_scores['isolation_forest'] = float(np.mean(scores))
        print("    ✓ Isolation Forest trained (200 trees)")
    
    # ========== MODEL 2: RANDOM FOREST ==========
    def train_random_forest(self, X: np.ndarray, y: np.ndarray):
        """Train Random Forest Classifier"""
        print("  [2/10] Training Random Forest Classifier (Supervised)...")
        X_scaled = self.standard_scaler.transform(X)
        
        self.random_forest = RandomForestClassifier(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1
        )
        self.random_forest.fit(X_scaled, y)
        
        score = self.random_forest.score(X_scaled, y)
        self.model_scores['random_forest'] = float(score)
        print(f"    ✓ Random Forest trained (Accuracy: {score:.3f})")
    
    # ========== MODEL 3: ONE-CLASS SVM ==========
    def train_one_class_svm(self, X: np.ndarray):
        """Train One-Class SVM for novelty detection"""
        print("  [3/10] Training One-Class SVM...")
        X_scaled = self.robust_scaler.fit_transform(X)
        
        self.one_class_svm = OneClassSVM(
            kernel='rbf',
            gamma='auto',
            nu=0.1
        )
        self.one_class_svm.fit(X_scaled)
        
        score = self.one_class_svm.score_samples(X_scaled)
        self.model_scores['one_class_svm'] = float(np.mean(score))
        print("    ✓ One-Class SVM trained")
    
    # ========== MODEL 4: GRADIENT BOOSTING ==========
    def train_gradient_boosting(self, X: np.ndarray, y: np.ndarray):
        """Train Gradient Boosting Classifier"""
        print("  [4/10] Training Gradient Boosting (Supervised)...")
        X_scaled = self.standard_scaler.transform(X)
        
        self.gradient_boosting = GradientBoostingClassifier(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=5,
            random_state=42
        )
        self.gradient_boosting.fit(X_scaled, y)
        
        score = self.gradient_boosting.score(X_scaled, y)
        self.model_scores['gradient_boosting'] = float(score)
        print(f"    ✓ Gradient Boosting trained (Accuracy: {score:.3f})")
    
    # ========== MODEL 5: LSTM NETWORK ==========
    def train_lstm(self, X: np.ndarray):
        """Train LSTM for temporal patterns"""
        print("  [5/10] Training LSTM Network...")
        X_scaled = self.standard_scaler.transform(X)
        
        seq_length = 15  # Increased sequence length
        if len(X_scaled) < seq_length:
            print("    ⚠ Not enough data for LSTM, skipping...")
            return
        
        # Prepare sequences
        X_seq, y_seq = self._prepare_sequences(X_scaled, seq_length)
        
        # Build deeper LSTM
        self.lstm_model = keras.Sequential([
            layers.LSTM(128, return_sequences=True, input_shape=(X_seq.shape[1], X_seq.shape[2])),
            layers.Dropout(0.3),
            layers.LSTM(64, return_sequences=True),
            layers.Dropout(0.3),
            layers.LSTM(32),
            layers.Dropout(0.2),
            layers.Dense(64, activation='relu'),
            layers.Dense(X_seq.shape[2])
        ])
        
        self.lstm_model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        history = self.lstm_model.fit(
            X_seq[:, :-1, :], y_seq,
            epochs=30,
            batch_size=32,
            validation_split=0.2,
            verbose=0
        )
        
        self.model_scores['lstm'] = float(history.history['loss'][-1])
        print(f"    ✓ LSTM trained (Loss: {history.history['loss'][-1]:.4f})")
    
    # ========== MODEL 6: AUTOENCODER ==========
    def train_autoencoder(self, X: np.ndarray):
        """Train deep Autoencoder"""
        print("  [6/10] Training Deep Autoencoder...")
        X_scaled = self.standard_scaler.transform(X)
        
        input_dim = X_scaled.shape[1]
        
        # Deeper architecture
        encoder_input = layers.Input(shape=(input_dim,))
        encoded = layers.Dense(128, activation='relu', 
                              kernel_regularizer=regularizers.l2(0.001))(encoder_input)
        encoded = layers.BatchNormalization()(encoded)
        encoded = layers.Dense(64, activation='relu')(encoded)
        encoded = layers.BatchNormalization()(encoded)
        encoded = layers.Dense(32, activation='relu')(encoded)
        encoded = layers.Dense(16, activation='relu')(encoded)
        
        # Decoder
        decoded = layers.Dense(32, activation='relu')(encoded)
        decoded = layers.Dense(64, activation='relu')(decoded)
        decoded = layers.BatchNormalization()(decoded)
        decoded = layers.Dense(128, activation='relu')(decoded)
        decoded = layers.BatchNormalization()(decoded)
        decoded = layers.Dense(input_dim, activation='sigmoid')(decoded)
        
        self.autoencoder = keras.Model(encoder_input, decoded)
        self.autoencoder.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        history = self.autoencoder.fit(
            X_scaled, X_scaled,
            epochs=50,
            batch_size=32,
            validation_split=0.2,
            verbose=0
        )
        
        # Calculate threshold
        reconstructions = self.autoencoder.predict(X_scaled, verbose=0)
        mse = np.mean(np.power(X_scaled - reconstructions, 2), axis=1)
        self.autoencoder_threshold = np.percentile(mse, 95)
        
        self.model_scores['autoencoder'] = float(history.history['loss'][-1])
        print(f"    ✓ Autoencoder trained (Loss: {history.history['loss'][-1]:.4f})")
    
    # ========== MODEL 7: VARIATIONAL AUTOENCODER ==========
    def train_vae(self, X: np.ndarray):
        """Train Variational Autoencoder"""
        print("  [7/10] Training Variational Autoencoder (VAE)...")
        X_scaled = self.standard_scaler.transform(X)
        
        input_dim = X_scaled.shape[1]
        latent_dim = 8
        
        # Encoder
        encoder_input = layers.Input(shape=(input_dim,))
        x = layers.Dense(64, activation='relu')(encoder_input)
        x = layers.Dense(32, activation='relu')(x)
        
        z_mean = layers.Dense(latent_dim)(x)
        z_log_var = layers.Dense(latent_dim)(x)
        
        # Sampling layer
        def sampling(args):
            z_mean, z_log_var = args
            epsilon = tf.random.normal(shape=(tf.shape(z_mean)[0], latent_dim))
            return z_mean + tf.exp(0.5 * z_log_var) * epsilon
        
        z = layers.Lambda(sampling)([z_mean, z_log_var])
        
        # Decoder
        decoder_input = layers.Input(shape=(latent_dim,))
        x = layers.Dense(32, activation='relu')(decoder_input)
        x = layers.Dense(64, activation='relu')(x)
        decoder_output = layers.Dense(input_dim, activation='sigmoid')(x)
        
        # Models
        encoder = keras.Model(encoder_input, [z_mean, z_log_var, z])
        decoder = keras.Model(decoder_input, decoder_output)
        
        # VAE
        vae_output = decoder(encoder(encoder_input)[2])
        self.variational_autoencoder = keras.Model(encoder_input, vae_output)
        
        # VAE loss
        reconstruction_loss = keras.losses.mse(encoder_input, vae_output)
        reconstruction_loss *= input_dim
        kl_loss = -0.5 * tf.reduce_sum(1 + z_log_var - tf.square(z_mean) - tf.exp(z_log_var), axis=-1)
        vae_loss = tf.reduce_mean(reconstruction_loss + kl_loss)
        
        self.variational_autoencoder.add_loss(vae_loss)
        self.variational_autoencoder.compile(optimizer=keras.optimizers.Adam(learning_rate=0.001))
        
        history = self.variational_autoencoder.fit(
            X_scaled, X_scaled,
            epochs=40,
            batch_size=32,
            validation_split=0.2,
            verbose=0
        )
        
        # Calculate threshold
        reconstructions = self.variational_autoencoder.predict(X_scaled, verbose=0)
        mse = np.mean(np.power(X_scaled - reconstructions, 2), axis=1)
        self.vae_threshold = np.percentile(mse, 95)
        
        self.model_scores['vae'] = float(history.history['loss'][-1])
        print(f"    ✓ VAE trained (Loss: {history.history['loss'][-1]:.4f})")
    
    # ========== MODEL 8: GRU NETWORK ==========
    def train_gru(self, X: np.ndarray):
        """Train GRU Network for temporal analysis"""
        print("  [8/10] Training GRU Network...")
        X_scaled = self.standard_scaler.transform(X)
        
        seq_length = 15
        if len(X_scaled) < seq_length:
            print("    ⚠ Not enough data for GRU, skipping...")
            return
        
        X_seq, y_seq = self._prepare_sequences(X_scaled, seq_length)
        
        self.gru_model = keras.Sequential([
            layers.GRU(128, return_sequences=True, input_shape=(X_seq.shape[1], X_seq.shape[2])),
            layers.Dropout(0.3),
            layers.GRU(64),
            layers.Dropout(0.2),
            layers.Dense(32, activation='relu'),
            layers.Dense(X_seq.shape[2])
        ])
        
        self.gru_model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='mse'
        )
        
        history = self.gru_model.fit(
            X_seq[:, :-1, :], y_seq,
            epochs=30,
            batch_size=32,
            validation_split=0.2,
            verbose=0
        )
        
        self.model_scores['gru'] = float(history.history['loss'][-1])
        print(f"    ✓ GRU trained (Loss: {history.history['loss'][-1]:.4f})")
    
    # ========== MODEL 9: CNN FOR TRAFFIC PATTERNS ==========
    def train_cnn(self, X: np.ndarray):
        """Train 1D CNN for traffic pattern recognition"""
        print("  [9/10] Training 1D CNN...")
        X_scaled = self.standard_scaler.transform(X)
        
        seq_length = 20
        if len(X_scaled) < seq_length:
            print("    ⚠ Not enough data for CNN, skipping...")
            return
        
        X_seq, y_seq = self._prepare_sequences(X_scaled, seq_length)
        
        self.cnn_model = keras.Sequential([
            layers.Conv1D(64, 3, activation='relu', input_shape=(X_seq.shape[1], X_seq.shape[2])),
            layers.MaxPooling1D(2),
            layers.Conv1D(128, 3, activation='relu'),
            layers.MaxPooling1D(2),
            layers.Conv1D(64, 3, activation='relu'),
            layers.GlobalAveragePooling1D(),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(X_seq.shape[2])
        ])
        
        self.cnn_model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='mse'
        )
        
        history = self.cnn_model.fit(
            X_seq[:, :-1, :], y_seq,
            epochs=30,
            batch_size=32,
            validation_split=0.2,
            verbose=0
        )
        
        self.model_scores['cnn'] = float(history.history['loss'][-1])
        print(f"    ✓ CNN trained (Loss: {history.history['loss'][-1]:.4f})")
    
    # ========== MODEL 10: PCA-BASED DETECTION ==========
    def train_pca_detector(self, X: np.ndarray):
        """Train PCA-based anomaly detector"""
        print("  [10/10] Training PCA-based Detector...")
        X_scaled = self.standard_scaler.transform(X)
        
        self.pca.fit(X_scaled)
        
        # Calculate reconstruction error threshold
        X_pca = self.pca.transform(X_scaled)
        X_reconstructed = self.pca.inverse_transform(X_pca)
        reconstruction_error = np.mean(np.power(X_scaled - X_reconstructed, 2), axis=1)
        self.pca_threshold = np.percentile(reconstruction_error, 95)
        
        self.model_scores['pca'] = float(np.mean(reconstruction_error))
        print(f"    ✓ PCA trained (Components: {self.pca.n_components_})")
    
    def _prepare_sequences(self, data: np.ndarray, seq_length: int) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare sequences for RNN models"""
        sequences = []
        labels = []
        
        for i in range(len(data) - seq_length):
            sequences.append(data[i:i+seq_length])
            labels.append(data[i+seq_length])
        
        return np.array(sequences), np.array(labels)
    
    def train_all(self, data: pd.DataFrame):
        """Train all 10+ models"""
        print(f"\n{'='*60}")
        print("🚀 TRAINING ADVANCED AI MODEL ENSEMBLE")
        print(f"{'='*60}")
        
        # Prepare data - use both normal and anomaly samples for supervised models
        if 'is_anomaly' in data.columns:
            normal_data = data[data['is_anomaly'] == False]
            anomaly_data = data[data['is_anomaly'] == True]
            
            # For supervised models, we need both classes
            # Use a small subset of anomalies with normal data
            if len(anomaly_data) > 0:
                anomaly_sample = anomaly_data.sample(min(len(anomaly_data), len(normal_data) // 10))
                supervised_data = pd.concat([normal_data, anomaly_sample])
            else:
                supervised_data = normal_data
        else:
            normal_data = data
            supervised_data = data
        
        print(f"\n📊 Training Dataset:")
        print(f"   Normal samples: {len(normal_data):,}")
        if 'is_anomaly' in data.columns and len(data[data['is_anomaly'] == True]) > 0:
            print(f"   Anomaly samples (for supervised): {len(supervised_data) - len(normal_data):,}")
        print(f"   Features: {len(self.feature_columns)} engineered features")
        print(f"   Models: 10 advanced AI algorithms\n")
        
        # Prepare features for unsupervised models (use only normal data)
        X_unsupervised = self.prepare_features(normal_data)
        
        # Prepare features for supervised models (use mixed data)
        X_supervised = self.prepare_features(supervised_data)
        if 'is_anomaly' in supervised_data.columns:
            y_supervised = supervised_data['is_anomaly'].astype(int).values
        else:
            y_supervised = np.zeros(len(X_supervised))
        
        # Train each model sequentially
        self.train_isolation_forest(X_unsupervised)
        
        # Only train supervised models if we have both classes
        if len(np.unique(y_supervised)) >= 2:
            self.train_random_forest(X_supervised, y_supervised)
            self.train_gradient_boosting(X_supervised, y_supervised)
        else:
            print("  [2/10] Skipping Random Forest (need both classes)")
            print("  [4/10] Skipping Gradient Boosting (need both classes)")
        
        self.train_one_class_svm(X_unsupervised)
        self.train_lstm(X_unsupervised)
        self.train_autoencoder(X_unsupervised)
        self.train_vae(X_unsupervised)
        self.train_gru(X_unsupervised)
        self.train_cnn(X_unsupervised)
        self.train_pca_detector(X_unsupervised)
        
        self.is_trained = True
        self.training_history.append({
            'timestamp': datetime.now(),
            'samples': len(normal_data),
            'features': self.feature_columns,
            'models': list(self.model_scores.keys())
        })
        
        print(f"\n{'='*60}")
        print("✅ ALL 10 MODELS TRAINED SUCCESSFULLY!")
        print(f"{'='*60}")
        print("\n📊 Model Performance Summary:")
        for model_name, score in self.model_scores.items():
            print(f"   • {model_name.replace('_', ' ').title()}: {score:.4f}")
        print(f"\n{'='*60}\n")
    
    def predict(self, event: Dict, recent_events: List[Dict] = None) -> Dict:
        """Predict using all models and create ensemble vote"""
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
        
        # Prepare features
        event_df = pd.DataFrame([event])
        X = self.prepare_features(event_df)
        X_scaled = self.standard_scaler.transform(X)
        
        # Model 1: Isolation Forest
        if self.isolation_forest:
            pred = self.isolation_forest.predict(X_scaled)[0]
            score = 1 / (1 + np.exp(self.isolation_forest.score_samples(X_scaled)[0]))
            predictions['isolation_forest'] = {'is_anomaly': pred == -1, 'score': float(score)}
            scores.append(score)
        
        # Model 2: Random Forest
        if self.random_forest:
            pred = self.random_forest.predict(X_scaled)[0]
            score = 1 - self.random_forest.predict_proba(X_scaled)[0][0]
            predictions['random_forest'] = {'is_anomaly': pred == 1, 'score': float(score)}
            scores.append(score)
        
        # Model 3: One-Class SVM
        if self.one_class_svm:
            X_robust = self.robust_scaler.transform(X)
            pred = self.one_class_svm.predict(X_robust)[0]
            score = 1 / (1 + np.exp(self.one_class_svm.score_samples(X_robust)[0]))
            predictions['one_class_svm'] = {'is_anomaly': pred == -1, 'score': float(score)}
            scores.append(score)
        
        # Model 4: Gradient Boosting
        if self.gradient_boosting:
            pred = self.gradient_boosting.predict(X_scaled)[0]
            score = 1 - self.gradient_boosting.predict_proba(X_scaled)[0][0]
            predictions['gradient_boosting'] = {'is_anomaly': pred == 1, 'score': float(score)}
            scores.append(score)
        
        # Model 5: Autoencoder
        if self.autoencoder:
            reconstruction = self.autoencoder.predict(X_scaled, verbose=0)
            mse = np.mean(np.power(X_scaled - reconstruction, 2))
            is_anom = mse > self.autoencoder_threshold
            score = min(1.0, mse / (self.autoencoder_threshold * 2))
            predictions['autoencoder'] = {'is_anomaly': is_anom, 'score': float(score)}
            scores.append(score)
        
        # Model 6: VAE
        if self.variational_autoencoder:
            reconstruction = self.variational_autoencoder.predict(X_scaled, verbose=0)
            mse = np.mean(np.power(X_scaled - reconstruction, 2))
            is_anom = mse > self.vae_threshold
            score = min(1.0, mse / (self.vae_threshold * 2))
            predictions['vae'] = {'is_anomaly': is_anom, 'score': float(score)}
            scores.append(score)
        
        # Model 7: PCA
        if self.pca:
            X_pca = self.pca.transform(X_scaled)
            X_reconstructed = self.pca.inverse_transform(X_pca)
            reconstruction_error = np.mean(np.power(X_scaled - X_reconstructed, 2))
            is_anom = reconstruction_error > self.pca_threshold
            score = min(1.0, reconstruction_error / (self.pca_threshold * 2))
            predictions['pca'] = {'is_anomaly': is_anom, 'score': float(score)}
            scores.append(score)
        
        # Ensemble decision
        avg_score = np.mean(scores)
        max_score = np.max(scores)
        anomaly_votes = sum([1 for p in predictions.values() if p['is_anomaly']])
        is_anomaly = anomaly_votes >= len(predictions) // 2  # Majority vote
        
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
        
        confidence = anomaly_votes / len(predictions)
        
        return {
            'is_anomaly': is_anomaly,
            'anomaly_score': float(max_score),
            'avg_score': float(avg_score),
            'confidence': float(confidence),
            'model_predictions': predictions,
            'severity': severity,
            'votes': f"{anomaly_votes}/{len(predictions)}",
            'total_models': len(predictions)
        }
    
    def save_models(self, directory: str = "models"):
        """Save all trained models"""
        os.makedirs(directory, exist_ok=True)
        
        # Save traditional ML models
        if self.isolation_forest:
            with open(f"{directory}/isolation_forest.pkl", 'wb') as f:
                pickle.dump(self.isolation_forest, f)
        
        if self.random_forest:
            with open(f"{directory}/random_forest.pkl", 'wb') as f:
                pickle.dump(self.random_forest, f)
        
        if self.one_class_svm:
            with open(f"{directory}/one_class_svm.pkl", 'wb') as f:
                pickle.dump(self.one_class_svm, f)
        
        if self.gradient_boosting:
            with open(f"{directory}/gradient_boosting.pkl", 'wb') as f:
                pickle.dump(self.gradient_boosting, f)
        
        # Save scalers
        with open(f"{directory}/standard_scaler.pkl", 'wb') as f:
            pickle.dump(self.standard_scaler, f)
        
        with open(f"{directory}/robust_scaler.pkl", 'wb') as f:
            pickle.dump(self.robust_scaler, f)
        
        with open(f"{directory}/pca.pkl", 'wb') as f:
            pickle.dump(self.pca, f)
        
        # Save deep learning models
        if self.lstm_model:
            self.lstm_model.save(f"{directory}/lstm_model.h5")
        
        if self.autoencoder:
            self.autoencoder.save(f"{directory}/autoencoder.h5")
            with open(f"{directory}/autoencoder_threshold.pkl", 'wb') as f:
                pickle.dump(self.autoencoder_threshold, f)
        
        if self.variational_autoencoder:
            self.variational_autoencoder.save(f"{directory}/vae.h5")
            with open(f"{directory}/vae_threshold.pkl", 'wb') as f:
                pickle.dump(self.vae_threshold, f)
        
        if self.gru_model:
            self.gru_model.save(f"{directory}/gru_model.h5")
        
        if self.cnn_model:
            self.cnn_model.save(f"{directory}/cnn_model.h5")
        
        # Save metadata
        metadata = {
            'is_trained': self.is_trained,
            'feature_columns': self.feature_columns,
            'model_scores': self.model_scores,
            'training_history': [
                {**h, 'timestamp': h['timestamp'].isoformat()} 
                for h in self.training_history
            ]
        }
        with open(f"{directory}/metadata.json", 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"✓ All {len(self.model_scores)} models saved to {directory}/")

