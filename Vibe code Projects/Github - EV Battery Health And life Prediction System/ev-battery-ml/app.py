import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
import os
from model import BatteryHealthPredictor

# Configure Streamlit page
st.set_page_config(
    page_title="EV Battery Health Predictor",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown(
    """
    <style>
    .css-1jc7ptx { padding-top: 2rem; }
    .metric-box { padding: 20px; border-radius: 10px; }
    </style>
    """,
    unsafe_allow_html=True
)

# Page header
st.title("🔋 EV Battery Health & Life Prediction System")
st.markdown("---")

# Initialize predictor
@st.cache_resource
def load_predictor():
    try:
        return BatteryHealthPredictor()
    except FileNotFoundError:
        return None

predictor = load_predictor()

# Sidebar - Instructions
with st.sidebar:
    st.header("📖 Instructions")
    st.markdown("""
    ### How to use:
    1. Enter your battery parameters in the form
    2. Click "Predict Battery Health"
    3. View predictions and alerts
    4. Check historical data
    
    ### Input Parameters:
    - **Voltage**: 3.0 - 4.2 V (nominal range)
    - **Current**: 0 - 200 A
    - **Temperature**: -20 to 60 °C
    - **Charge Cycles**: Number of complete charge cycles
    - **Battery Age**: Age in months
    
    ### About:
    ML-powered system for predicting EV battery health
    and remaining useful life.
    """)

# Main content
if predictor is None:
    st.error("❌ Model not found! Please run train.py first.")
    st.info("To train the model, run: `python train.py`")
else:
    # Create two columns
    col1, col2 = st.columns([1, 1])
    
    # Left column - Input Form
    with col1:
        st.header("📊 Battery Parameters")
        
        with st.form("prediction_form"):
            voltage = st.slider(
                "Voltage (V)",
                min_value=3.0,
                max_value=4.2,
                value=3.8,
                step=0.1,
                help="Battery nominal voltage"
            )
            
            current = st.slider(
                "Current (A)",
                min_value=0,
                max_value=200,
                value=100,
                step=10,
                help="Current draw in amperes"
            )
            
            temperature = st.slider(
                "Temperature (°C)",
                min_value=-20,
                max_value=60,
                value=25,
                step=1,
                help="Battery operating temperature"
            )
            
            charge_cycles = st.number_input(
                "Charge Cycles",
                min_value=0,
                max_value=10000,
                value=2000,
                step=100,
                help="Total number of charge cycles"
            )
            
            battery_age_months = st.number_input(
                "Battery Age (months)",
                min_value=0,
                max_value=120,
                value=48,
                step=1,
                help="Battery age in months"
            )
            
            submitted = st.form_submit_button(
                "🔍 Predict Battery Health",
                use_container_width=True,
                type="primary"
            )
    
    # Right column - Results
    with col2:
        st.header("📈 Prediction Results")
        
        if submitted:
            # Get prediction
            result = predictor.get_full_prediction(
                voltage,
                current,
                temperature,
                charge_cycles,
                battery_age_months
            )
            
            # Save prediction to data.json
            predictor.save_prediction(result)
            
            # Display State of Health
            soh = result['prediction']['state_of_health']
            classification = result['prediction']['classification']
            color = result['prediction']['color']
            description = result['prediction']['description']
            remaining_life = result['prediction']['remaining_useful_life_months']
            
            # Create metrics display
            st.subheader("Health Metrics")
            
            col_m1, col_m2 = st.columns(2)
            
            with col_m1:
                # SoH gauge
                fig, ax = plt.subplots(figsize=(4, 3))
                
                # Create gauge chart
                colors = ['#ff6b6b', '#ffd93d', '#6bcf7f']
                thresholds = [40, 75, 100]
                
                for i, (color, threshold) in enumerate(zip(colors, thresholds)):
                    start = thresholds[i-1] if i > 0 else 0
                    ax.barh(0, threshold - start, left=start, height=1, color=color, edgecolor='white', linewidth=2)
                
                # Add pointer
                ax.plot([soh, soh], [-0.3, 0.3], 'k-', linewidth=3)
                ax.text(soh, 0.5, f'{soh}%', ha='center', fontsize=14, fontweight='bold')
                
                ax.set_xlim(0, 100)
                ax.set_ylim(-0.5, 1)
                ax.set_xticks([0, 40, 75, 100])
                ax.set_xticklabels(['0%', '40%', '75%', '100%'])
                ax.set_yticks([])
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_visible(False)
                ax.set_title('State of Health (SoH)', fontweight='bold')
                
                st.pyplot(fig, use_container_width=True)
            
            with col_m2:
                st.metric("Classification", classification, delta=description)
                st.metric("Remaining Life", f"{remaining_life} months")
            
            # Alert section
            st.subheader("⚠️ Alert Status")
            if result['alert']['triggered']:
                st.error(result['alert']['message'])
                st.warning("🚨 IMMEDIATE ACTION REQUIRED!")
            else:
                st.success(f"✅ Battery health is {classification}. Continue normal operation.")
            
            st.markdown("---")
            
            # Degradation trend visualization
            st.subheader("📉 Battery Degradation Analysis")
            
            # Create degradation trend
            age_progression = np.linspace(battery_age_months, battery_age_months + 60, 50)
            cycle_progression = np.linspace(charge_cycles, charge_cycles + 2000, 50)
            
            # Estimate SoH at different ages
            soh_trend = []
            for age in age_progression:
                pred = predictor.predict_soh(voltage, current, temperature, charge_cycles, age)
                soh_trend.append(pred)
            
            # Plot degradation
            fig, ax = plt.subplots(figsize=(8, 5))
            ax.plot(age_progression, soh_trend, linewidth=2.5, color='#3b82f6', marker='o', markersize=3)
            ax.axhline(y=80, color='red', linestyle='--', label='End of Life Threshold (80%)', linewidth=1.5)
            ax.axhline(y=40, color='orange', linestyle='--', label='Critical Threshold (40%)', linewidth=1.5)
            ax.axhline(y=20, color='darkred', linestyle='--', label='Dangerous Threshold (20%)', linewidth=1.5)
            ax.fill_between(age_progression, 0, 40, alpha=0.1, color='red', label='Critical Zone')
            
            ax.set_xlabel('Battery Age (months)', fontsize=11, fontweight='bold')
            ax.set_ylabel('State of Health (%)', fontsize=11, fontweight='bold')
            ax.set_title('Predicted SoH Degradation Trend', fontsize=12, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend(loc='lower left', fontsize=9)
            ax.set_ylim(0, 105)
            
            st.pyplot(fig, use_container_width=True)
            
            # Display prediction details
            st.subheader("📋 Prediction Details")
            
            details_col1, details_col2 = st.columns(2)
            
            with details_col1:
                st.info(f"""
                **Input Parameters:**
                - Voltage: {voltage} V
                - Current: {current} A
                - Temperature: {temperature}°C
                - Charge Cycles: {int(charge_cycles)}
                - Battery Age: {int(battery_age_months)} months
                """)
            
            with details_col2:
                st.success(f"""
                **Prediction Output:**
                - State of Health: {soh}%
                - Classification: {classification}
                - Remaining Life: {remaining_life} months
                - Model Confidence: High
                """)
        else:
            st.info("👈 Enter battery parameters and click 'Predict Battery Health' to get started!")

# Historical Data Section
st.markdown("---")
st.header("📊 Historical Predictions")

data_file = 'data.json'
if os.path.exists(data_file):
    try:
        with open(data_file, 'r') as f:
            all_predictions = json.load(f)
        
        if all_predictions:
            # Create DataFrame from predictions
            predictions_df = pd.DataFrame([
                {
                    'Timestamp': p['timestamp'],
                    'SoH (%)': p['prediction']['state_of_health'],
                    'Classification': p['prediction']['classification'],
                    'Remaining Life (months)': p['prediction']['remaining_useful_life_months'],
                    'Voltage (V)': p['input']['voltage'],
                    'Temperature (°C)': p['input']['temperature'],
                    'Charge Cycles': p['input']['charge_cycles']
                }
                for p in all_predictions
            ])
            
            # Display table
            st.dataframe(predictions_df, use_container_width=True)
            
            # Summary statistics
            col_stat1, col_stat2, col_stat3 = st.columns(3)
            
            with col_stat1:
                st.metric(
                    "Latest SoH",
                    f"{all_predictions[-1]['prediction']['state_of_health']}%"
                )
            
            with col_stat2:
                st.metric(
                    "Average SoH",
                    f"{predictions_df['SoH (%)'].mean():.1f}%"
                )
            
            with col_stat3:
                st.metric(
                    "Total Predictions",
                    len(all_predictions)
                )
            
            # SoH trend over time
            if len(all_predictions) > 1:
                st.subheader("SoH Trend Over Time")
                
                fig, ax = plt.subplots(figsize=(10, 5))
                soh_values = [p['prediction']['state_of_health'] for p in all_predictions]
                time_indices = range(len(soh_values))
                
                ax.plot(time_indices, soh_values, marker='o', linewidth=2, markersize=6, color='#3b82f6')
                ax.fill_between(time_indices, soh_values, alpha=0.3, color='#3b82f6')
                ax.axhline(y=80, color='red', linestyle='--', label='EOL Threshold', alpha=0.5)
                ax.set_xlabel('Prediction #', fontsize=11, fontweight='bold')
                ax.set_ylabel('State of Health (%)', fontsize=11, fontweight='bold')
                ax.set_title('SoH Trend Across All Predictions', fontsize=12, fontweight='bold')
                ax.grid(True, alpha=0.3)
                ax.legend()
                
                st.pyplot(fig, use_container_width=True)
        else:
            st.info("No predictions recorded yet.")
    except:
        st.warning("Error reading prediction history.")
else:
    st.info("No prediction data saved yet. Make a prediction to get started!")

# Footer
st.markdown("---")
st.markdown(
    """
    <center>
    <small>EV Battery Health & Life Prediction System (MVP) | Powered by ML</small>
    </center>
    """,
    unsafe_allow_html=True
)
