"""
Step 1: Generate Massive Training Dataset
Run this first to create comprehensive training data
"""
import argparse
from enhanced_traffic_simulator import EnhancedTrafficSimulator

def main():
    parser = argparse.ArgumentParser(description='Generate massive training dataset')
    parser.add_argument('--days', type=int, default=30, help='Number of days to simulate')
    parser.add_argument('--events', type=int, default=10000, help='Events per day')
    parser.add_argument('--output', type=str, default='massive_training_data.csv', help='Output filename')
    
    args = parser.parse_args()
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        HEALTHCARE SECURITY SYSTEM                            ║
║        Training Data Generator                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

Configuration:
  • Period: {args.days} days
  • Events per day: {args.events:,}
  • Total events: {args.days * args.events:,}
  • Output file: {args.output}

""")
    
    input("Press Enter to start data generation...")
    
    # Create simulator
    simulator = EnhancedTrafficSimulator()
    
    # Generate massive dataset
    df = simulator.generate_massive_dataset(days=args.days, events_per_day=args.events)
    
    # Save to file
    print(f"\n💾 Saving dataset to '{args.output}'...")
    df.to_csv(args.output, index=False)
    
    file_size_mb = len(df) * 100 / (1024 * 1024)  # Rough estimate
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        ✅ DATA GENERATION COMPLETE!                          ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

Generated Dataset:
  • Total Events: {len(df):,}
  • Normal Traffic: {len(df[df['is_anomaly'] == False]):,} ({len(df[df['is_anomaly'] == False])/len(df)*100:.1f}%)
  • Anomalies: {len(df[df['is_anomaly'] == True]):,} ({len(df[df['is_anomaly'] == True])/len(df)*100:.1f}%)
  • File Size: ~{file_size_mb:.1f} MB
  • Saved to: {args.output}

Next Step:
  Run: python3 train_enhanced_models.py

""")

if __name__ == "__main__":
    main()

