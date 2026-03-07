import pickle
import json
import os
from datetime import datetime
import numpy as np

class BatteryHealthPredictor:
    """
    Load pre-trained model and make predictions on battery health
    """
    
    def __init__(self, model_path='battery_model.pkl'):
        """Load the trained model"""
        self.model_path = model_path
        self.model = None
        self.load_model()
    
    def load_model(self):
        """Load model from pickle file"""
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model file not found: {self.model_path}")
        
        with open(self.model_path, 'rb') as f:
            self.model = pickle.load(f)
        
        print(f"Model loaded successfully from {self.model_path}")
    
    def predict_soh(self, voltage, current, temperature, charge_cycles, battery_age_months):
        """
        Predict State of Health (SoH) using the trained model
        
        Parameters:
        - voltage (float): Battery voltage in volts
        - current (float): Current in amperes
        - temperature (float): Temperature in celsius
        - charge_cycles (int): Number of charge cycles
        - battery_age_months (int): Battery age in months
        
        Returns:
        - float: Predicted SoH percentage (0-100)
        """
        # Prepare input features
        features = np.array([[voltage, current, temperature, charge_cycles, battery_age_months]])
        
        # Make prediction
        soh_prediction = self.model.predict(features)[0]
        
        # Ensure prediction is within bounds
        soh_prediction = np.clip(soh_prediction, 20, 100)
        
        return round(soh_prediction, 2)
    
    def classify_health(self, soh):
        """
        Classify battery health based on SoH percentage
        
        Returns:
        - tuple: (classification_label, color_code, description)
        """
        if soh > 75:
            return ("Good", "green", "Battery health is excellent. No action required.")
        elif soh >= 40:
            return ("Moderate", "yellow", "Battery health is declining. Monitor closely.")
        else:
            return ("Critical", "red", "Battery health is low. Replacement recommended soon.")
    
    def calculate_remaining_life(self, soh, battery_age_months):
        """
        Estimate remaining useful life based on SoH and degradation trend
        
        Assumptions:
        - Battery reaches end of life at SoH = 80% (practical threshold)
        - Degradation rate increases as SoH decreases
        
        Returns:
        - int: Estimated remaining months
        """
        # End-of-life threshold (industry standard for EV batteries)
        EOL_THRESHOLD = 80
        
        if soh >= EOL_THRESHOLD:
            # Battery is still within warranty period, estimate based on age
            estimated_remaining_months = 120 - battery_age_months  # Assume 10-year life
        else:
            # Estimate based on remaining SoH
            # Degradation accelerates as SoH drops
            remaining_soh = soh - EOL_THRESHOLD
            
            if remaining_soh <= 0:
                estimated_remaining_months = 1  # Critical, replace immediately
            else:
                # Rough estimate: 1% SoH loss ≈ 2-3 months depending on usage
                estimated_remaining_months = max(1, int(remaining_soh * 2.5))
        
        return estimated_remaining_months
    
    def check_alert(self, soh):
        """
        Check if battery health alert should be triggered
        
        Returns:
        - tuple: (alert_triggered, alert_message)
        """
        CRITICAL_THRESHOLD = 20
        
        if soh < CRITICAL_THRESHOLD:
            alert_message = (
                f"⚠️ CRITICAL ALERT ⚠️\n\n"
                f"Battery State of Health: {soh}%\n"
                f"Battery health is CRITICALLY LOW.\n"
                f"REPLACEMENT RECOMMENDED WITHIN 1-2 MONTHS.\n\n"
                f"Continued use may result in:\n"
                f"• Reduced driving range\n"
                f"• Unexpected vehicle shutdown\n"
                f"• Potential safety hazard"
            )
            return True, alert_message
        else:
            return False, ""
    
    def get_full_prediction(self, voltage, current, temperature, charge_cycles, battery_age_months):
        """
        Get complete prediction including SoH, classification, remaining life, and alert
        
        Returns:
        - dict: Complete prediction results
        """
        # Predict SoH
        soh = self.predict_soh(voltage, current, temperature, charge_cycles, battery_age_months)
        
        # Classify health
        classification, color, description = self.classify_health(soh)
        
        # Calculate remaining life
        remaining_life = self.calculate_remaining_life(soh, battery_age_months)
        
        # Check alert
        alert_triggered, alert_message = self.check_alert(soh)
        
        # Create result dictionary
        result = {
            'timestamp': datetime.now().isoformat(),
            'input': {
                'voltage': voltage,
                'current': current,
                'temperature': temperature,
                'charge_cycles': int(charge_cycles),
                'battery_age_months': int(battery_age_months)
            },
            'prediction': {
                'state_of_health': soh,
                'classification': classification,
                'color': color,
                'description': description,
                'remaining_useful_life_months': remaining_life
            },
            'alert': {
                'triggered': alert_triggered,
                'message': alert_message
            }
        }
        
        return result
    
    def save_prediction(self, result, data_file='data.json'):
        """
        Save prediction to JSON file for record keeping
        """
        predictions = []
        
        # Load existing predictions
        if os.path.exists(data_file):
            try:
                with open(data_file, 'r') as f:
                    predictions = json.load(f)
            except:
                predictions = []
        
        # Append new prediction
        predictions.append(result)
        
        # Save updated predictions
        with open(data_file, 'w') as f:
            json.dump(predictions, f, indent=2)

# Example usage
if __name__ == "__main__":
    # Initialize predictor
    predictor = BatteryHealthPredictor()
    
    # Example input
    test_input = {
        'voltage': 3.8,
        'current': 100,
        'temperature': 25,
        'charge_cycles': 2000,
        'battery_age_months': 48
    }
    
    print("\n" + "="*60)
    print("EXAMPLE PREDICTION")
    print("="*60)
    print(f"Input: {test_input}")
    
    # Get prediction
    result = predictor.get_full_prediction(**test_input)
    
    # Display results
    print("\nPREDICTION RESULTS:")
    print(f"State of Health: {result['prediction']['state_of_health']}%")
    print(f"Classification: {result['prediction']['classification']}")
    print(f"Remaining Useful Life: {result['prediction']['remaining_useful_life_months']} months")
    
    if result['alert']['triggered']:
        print(f"\n{result['alert']['message']}")
    
    # Save prediction
    predictor.save_prediction(result)
    print(f"\nPrediction saved to data.json")
