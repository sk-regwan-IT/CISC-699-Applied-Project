"""
Step 2: Train All 10 AI Models
Run this after generating training data
"""
import argparse
import pandas as pd
from enhanced_ai_models import AdvancedModelEnsemble
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(description='Train all enhanced AI models')
    parser.add_argument('--input', type=str, default='massive_training_data.csv', help='Input training data file')
    parser.add_argument('--models_dir', type=str, default='models', help='Directory to save models')
    
    args = parser.parse_args()
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        HEALTHCARE SECURITY SYSTEM                            ║
║        Enhanced AI Model Trainer                             ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

Configuration:
  • Training data: {args.input}
  • Models to train: 10
  • Output directory: {args.models_dir}/

Models to be trained:
  1. Isolation Forest (200 trees)
  2. Random Forest (200 estimators)
  3. One-Class SVM (RBF kernel)
  4. Gradient Boosting (200 estimators)
  5. LSTM Network (3 layers, 128 units)
  6. Deep Autoencoder (6 layers)
  7. Variational Autoencoder (VAE)
  8. GRU Network (2 layers)
  9. 1D CNN (Convolutional)
  10. PCA Detector (8 components)

""")
    
    input("Press Enter to start training...")
    
    # Load training data
    print(f"\n📂 Loading training data from '{args.input}'...")
    try:
        df = pd.read_csv(args.input)
        print(f"✓ Loaded {len(df):,} events")
    except FileNotFoundError:
        print(f"""
❌ Error: Training data file '{args.input}' not found!

Please run Step 1 first:
  python3 generate_training_data.py

""")
        return
    
    # Convert timestamp if needed
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Create and train model ensemble
    print("\n🤖 Initializing AI Model Ensemble...")
    models = AdvancedModelEnsemble()
    
    # Start training
    start_time = datetime.now()
    
    models.train_all(df)
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    # Save models
    print(f"\n💾 Saving all models to '{args.models_dir}/'...")
    models.save_models(directory=args.models_dir)
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        ✅ MODEL TRAINING COMPLETE!                           ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

Training Summary:
  • Models trained: {len(models.model_scores)}
  • Training time: {duration:.1f} seconds ({duration/60:.1f} minutes)
  • Training samples: {len(df):,}
  • Features engineered: {len(models.feature_columns)}

Model Performance:""")
    
    for i, (model_name, score) in enumerate(models.model_scores.items(), 1):
        print(f"  {i:2d}. {model_name.replace('_', ' ').title():30s} {score:.4f}")
    
    print(f"""
All models saved to: {args.models_dir}/

Next Step:
  Run the enhanced dashboard:
    python3 -m streamlit run enhanced_app.py

  Or test the basic dashboard:
    python3 -m streamlit run app.py

""")

if __name__ == "__main__":
    main()

