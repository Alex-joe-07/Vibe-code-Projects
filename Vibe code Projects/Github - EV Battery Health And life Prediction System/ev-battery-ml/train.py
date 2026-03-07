import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import warnings

warnings.filterwarnings('ignore')

# Set random seed for reproducibility
np.random.seed(42)

def generate_synthetic_data(n_samples=300):
    """
    Generate synthetic EV battery degradation data
    
    Features:
    - voltage (V): 3.0 to 4.2V (lithium battery range)
    - current (A): 0 to 200A
    - temperature (C): -20 to 60°C
    - charge_cycles: 0 to 5000
    - battery_age_months: 0 to 120
    
    Target:
    - State of Health (SoH %): 100% to 20%
    """
    
    print("Generating synthetic battery degradation data...")
    
    # Generate features
    voltage = np.random.uniform(3.0, 4.2, n_samples)
    current = np.random.uniform(0, 200, n_samples)
    temperature = np.random.uniform(-20, 60, n_samples)
    charge_cycles = np.random.uniform(0, 5000, n_samples)
    battery_age_months = np.random.uniform(0, 120, n_samples)
    
    # Calculate SoH based on degradation logic
    # Higher cycles → lower SoH
    # Higher temperature → faster degradation
    # Higher age → lower SoH
    # Voltage affects SoH (lower voltage = worse health)
    
    base_soh = 100
    
    # Degradation from cycles (every 1000 cycles ~10% degradation)
    cycle_degradation = (charge_cycles / 500) * 0.08
    
    # Degradation from age (every 10 months ~2% degradation)
    age_degradation = (battery_age_months / 60) * 0.15
    
    # Temperature effects (optimal at 25°C, 2% loss per 10°C deviation)
    temp_deviation = np.abs(temperature - 25)
    temp_degradation = (temp_deviation / 10) * 0.03
    
    # Voltage effect (lower voltage = worse health)
    voltage_degradation = (4.2 - voltage) * 5
    
    # Calculate final SoH
    soh = base_soh - cycle_degradation - age_degradation - temp_degradation - voltage_degradation
    
    # Add some random noise to make it realistic
    soh += np.random.normal(0, 2, n_samples)
    
    # Ensure SoH stays within realistic bounds (20% to 100%)
    soh = np.clip(soh, 20, 100)
    
    # Create DataFrame
    data = pd.DataFrame({
        'voltage': voltage,
        'current': current,
        'temperature': temperature,
        'charge_cycles': charge_cycles,
        'battery_age_months': battery_age_months,
        'soh': soh
    })
    
    print(f"Generated {n_samples} samples")
    print(f"SoH range: {data['soh'].min():.2f}% - {data['soh'].max():.2f}%")
    
    return data

def train_model(data):
    """
    Train RandomForestRegressor on battery data
    """
    print("\nPreparing data for training...")
    
    # Separate features and target
    X = data[['voltage', 'current', 'temperature', 'charge_cycles', 'battery_age_months']]
    y = data['soh']
    
    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"Training set size: {len(X_train)}")
    print(f"Testing set size: {len(X_test)}")
    
    # Train RandomForestRegressor
    print("\nTraining RandomForestRegressor...")
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate model
    print("\nEvaluating model...")
    y_pred = model.predict(X_test)
    
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Mean Squared Error (MSE): {mse:.4f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
    print(f"Mean Absolute Error (MAE): {mae:.4f}")
    print(f"R² Score: {r2:.4f}")
    
    # Feature importance
    print("\nFeature Importance:")
    feature_importance = pd.DataFrame({
        'feature': ['voltage', 'current', 'temperature', 'charge_cycles', 'battery_age_months'],
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(feature_importance.to_string(index=False))
    
    return model

def save_model(model, filename='battery_model.pkl'):
    """
    Save trained model to pickle file
    """
    print(f"\nSaving model to {filename}...")
    with open(filename, 'wb') as f:
        pickle.dump(model, f)
    print("Model saved successfully!")

def main():
    print("="*60)
    print("EV BATTERY HEALTH & LIFE PREDICTION SYSTEM - MODEL TRAINING")
    print("="*60)
    
    # Generate synthetic data
    data = generate_synthetic_data(n_samples=300)
    
    # Save data snapshot
    data.to_csv('battery_training_data.csv', index=False)
    print("\nTraining data saved to battery_training_data.csv")
    
    # Train model
    model = train_model(data)
    
    # Save model
    save_model(model)
    
    print("\n" + "="*60)
    print("TRAINING COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
