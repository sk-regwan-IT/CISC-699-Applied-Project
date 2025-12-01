"""
Master Launcher for Enhanced Healthcare Security System
Runs all steps in serial order with clear guidance
"""
import os
import sys
import subprocess

def print_header(title):
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")

def print_step(step_num, title, description):
    print(f"\n{'─'*70}")
    print(f"STEP {step_num}: {title}")
    print(f"{'─'*70}")
    print(f"{description}\n")

def run_command(command, description):
    print(f"🔄 {description}...")
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"❌ Error: {description} failed!")
        return False
    print(f"✅ {description} completed!")
    return True

def main():
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║        🏥 HEALTHCARE SECURITY SYSTEM - ENHANCED VERSION              ║
║                                                                      ║
║        AI-Driven Real-Time Anomaly Detection                         ║
║        with 10 Advanced Models + Massive Dataset                     ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝

This launcher will guide you through the complete setup process.

Enhanced System Features:
  ✅ 10 Advanced AI Models (vs 3 basic)
  ✅ 30,000+ Training Events (vs 1,500 basic)
  ✅ 35 Healthcare Devices (vs 9 basic)
  ✅ 8 Attack Scenarios (vs 5 basic)
  ✅ Serial Step-by-Step Training
  ✅ Advanced Feature Engineering

The process will take approximately 10-15 minutes total.
""")
    
    choice = input("Do you want to proceed? (yes/no): ").strip().lower()
    if choice not in ['yes', 'y']:
        print("\nSetup cancelled.")
        return
    
    # Check if training data exists
    data_exists = os.path.exists('massive_training_data.csv')
    models_exist = os.path.exists('models/metadata.json')
    
    print_header("SETUP OVERVIEW")
    
    if data_exists and models_exist:
        print("✅ Training data found")
        print("✅ Trained models found")
        print("\nYou can skip to running the dashboard!")
        
        choice = input("\nWhat would you like to do?\n  1. Re-train everything\n  2. Skip to dashboard\n\nChoice (1 or 2): ").strip()
        
        if choice == '2':
            print_step(3, "LAUNCH DASHBOARD", "Opening the enhanced dashboard...")
            run_command("python3 -m streamlit run app.py", "Launching dashboard")
            return
    
    # STEP 1: Generate Training Data
    print_step(
        1,
        "GENERATE TRAINING DATA",
        """This step creates a massive dataset with:
  • 30,000+ network events
  • 35 healthcare devices (IoMT, servers, workstations)
  • 8 different attack types
  • Realistic time-based traffic patterns
  
Estimated time: 2-3 minutes"""
    )
    
    if not data_exists:
        choice = input("Generate training data? (yes/no): ").strip().lower()
        if choice not in ['yes', 'y']:
            print("\n❌ Training data is required. Exiting...")
            return
        
        if not run_command("python3 generate_training_data.py", "Generating training data"):
            return
    else:
        print("✅ Training data already exists (massive_training_data.csv)")
        choice = input("Regenerate training data? (yes/no): ").strip().lower()
        if choice in ['yes', 'y']:
            if not run_command("python3 generate_training_data.py", "Regenerating training data"):
                return
    
    # STEP 2: Train Models
    print_step(
        2,
        "TRAIN ALL 10 AI MODELS",
        """This step trains all models in serial order:
  [1/10] Isolation Forest (200 trees)
  [2/10] Random Forest (200 estimators)
  [3/10] One-Class SVM (RBF kernel)
  [4/10] Gradient Boosting (200 estimators)
  [5/10] LSTM Network (3 layers, 128 units)
  [6/10] Deep Autoencoder (6 layers: 128→64→32→16→32→64→128)
  [7/10] Variational Autoencoder (VAE with KL divergence)
  [8/10] GRU Network (2 layers: 128→64)
  [9/10] 1D CNN (3 conv layers with pooling)
  [10/10] PCA Detector (8 principal components)
  
Estimated time: 5-10 minutes"""
    )
    
    if not models_exist or choice in ['yes', 'y']:
        choice = input("Train all 10 models? (yes/no): ").strip().lower()
        if choice not in ['yes', 'y']:
            print("\n❌ Models are required. Exiting...")
            return
        
        if not run_command("python3 train_enhanced_models.py", "Training all models"):
            return
    else:
        print("✅ Trained models already exist")
        choice = input("Retrain models? (yes/no): ").strip().lower()
        if choice in ['yes', 'y']:
            if not run_command("python3 train_enhanced_models.py", "Retraining all models"):
                return
    
    # STEP 3: Launch Dashboard
    print_step(
        3,
        "LAUNCH DASHBOARD",
        """The dashboard will open in your browser with:
  • Real-time monitoring
  • 10-model ensemble detection
  • Live threat visualization
  • Model performance metrics
  • Automated response controls
  • Compliance reporting"""
    )
    
    choice = input("Launch dashboard now? (yes/no): ").strip().lower()
    if choice not in ['yes', 'y']:
        print(f"""
Setup complete! You can launch the dashboard later with:
  python3 -m streamlit run app.py

All files are ready in the current directory.
""")
        return
    
    print_header("LAUNCHING DASHBOARD")
    
    print("""
📊 Dashboard will open at: http://localhost:8501

Features available:
  • 🏠 Dashboard - Real-time monitoring
  • 🤖 AI Models - View all 10 trained models
  • 🌐 Threat Intelligence - IP reputation checks
  • 🛡️ Automated Response - Defense actions
  • 📊 Compliance Reports - HIPAA/HITECH/GDPR
  • ⚙️ Settings - System configuration

Press Ctrl+C in terminal to stop the server.
""")
    
    input("Press Enter to launch...")
    
    # Launch dashboard
    subprocess.run("python3 -m streamlit run app.py", shell=True)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Setup interrupted. Goodbye!")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        print("\nPlease check the error message and try again.")

