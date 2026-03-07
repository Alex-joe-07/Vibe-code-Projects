"""
Configuration and Constants for EV Battery Health & Life Prediction System
"""

# ============================================================================
# BATTERY PARAMETERS RANGES
# ============================================================================

# Voltage range (Lithium battery typical)
VOLTAGE_MIN = 3.0  # Volts
VOLTAGE_MAX = 4.2  # Volts
VOLTAGE_DEFAULT = 3.8  # Volts

# Current range
CURRENT_MIN = 0  # Amperes
CURRENT_MAX = 200  # Amperes
CURRENT_DEFAULT = 100  # Amperes

# Temperature range
TEMPERATURE_MIN = -20  # Celsius
TEMPERATURE_MAX = 60  # Celsius
TEMPERATURE_DEFAULT = 25  # Celsius
TEMPERATURE_OPTIMAL = 25  # Celsius (minimal degradation)

# Charge cycles range
CYCLES_MIN = 0
CYCLES_MAX = 10000
CYCLES_DEFAULT = 2000

# Battery age range
AGE_MIN = 0  # Months
AGE_MAX = 120  # Months (10 years)
AGE_DEFAULT = 48  # Months

# ============================================================================
# STATE OF HEALTH (SoH) THRESHOLDS
# ============================================================================

SOH_EXCELLENT = 95  # >95% = Excellent condition
SOH_GOOD = 75  # 75-95% = Good condition
SOH_MODERATE = 40  # 40-75% = Moderate condition
SOH_CRITICAL = 20  # <20% = Critical condition

# End of Life threshold
EOL_THRESHOLD = 80  # Battery EOL at 80% SoH (industry standard)

# ============================================================================
# ALERT THRESHOLDS
# ============================================================================

ALERT_CRITICAL_THRESHOLD = 20  # SoH% - Trigger critical alert below this

# Alert messages
ALERT_CRITICAL_MESSAGE = (
    "⚠️ CRITICAL ALERT ⚠️\n\n"
    "Battery State of Health: {soh}%\n"
    "Battery health is CRITICALLY LOW.\n"
    "REPLACEMENT RECOMMENDED WITHIN 1-2 MONTHS.\n\n"
    "Continued use may result in:\n"
    "• Reduced driving range\n"
    "• Unexpected vehicle shutdown\n"
    "• Potential safety hazard"
)

# Health classification messages
HEALTH_CLASSIFICATION = {
    'Good': {
        'color': 'green',
        'emoji': '🟢',
        'description': 'Battery health is excellent. No action required.'
    },
    'Moderate': {
        'color': 'yellow',
        'emoji': '🟡',
        'description': 'Battery health is declining. Monitor closely.'
    },
    'Critical': {
        'color': 'red',
        'emoji': '🔴',
        'description': 'Battery health is low. Replacement recommended soon.'
    }
}

# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

MODEL_FILE = 'battery_model.pkl'
DATA_FILE = 'data.json'
TRAINING_DATA_FILE = 'battery_training_data.csv'

# Training parameters
SYNTHETIC_SAMPLES = 300  # Number of synthetic samples to generate
TEST_SIZE = 0.2  # 20% for testing, 80% for training
RANDOM_SEED = 42

# RandomForestRegressor hyperparameters
RF_N_ESTIMATORS = 100  # Number of trees
RF_MAX_DEPTH = 15  # Maximum tree depth
RF_MIN_SAMPLES_SPLIT = 5
RF_MIN_SAMPLES_LEAF = 2

# ============================================================================
# DEGRADATION SIMULATION PARAMETERS
# ============================================================================

# Cycle degradation: ~10% loss per 500 cycles
CYCLE_DEGRADATION_FACTOR = 500  # Cycles per ~8% degradation
CYCLE_DEGRADATION_RATE = 0.08

# Age degradation: ~15% loss per 60 months (5 years)
AGE_DEGRADATION_FACTOR = 60  # Months per ~15% degradation
AGE_DEGRADATION_RATE = 0.15

# Temperature degradation: ~3% loss per 10°C deviation from optimal
TEMP_DEGRADATION_OPTIMAL = 25  # Celsius
TEMP_DEGRADATION_PER_10C = 0.03  # 3% per 10°C

# Voltage degradation: ~5% per 0.1V drop from full charge
VOLTAGE_DEGRADATION_FACTOR = 5

# ============================================================================
# REMAINING USEFUL LIFE (RUL) CALCULATION
# ============================================================================

# Degradation rate assumptions
MONTHS_PER_1PERCENT_SOH = 2.5  # Conservative estimate
ASSUMED_BATTERY_LIFETIME = 120  # Months (10 years)

# ============================================================================
# UI CONFIGURATION (Streamlit)
# ============================================================================

APP_TITLE = "🔋 EV Battery Health & Life Prediction System"
APP_SUBTITLE = "ML-powered battery health diagnostics"

# Sidebar config
INSTRUCTIONS_TEXT = """
### How to use:
1. Enter your battery parameters using sliders
2. Click "Predict Battery Health"
3. View predictions and performance metrics
4. Check historical data at the bottom

### Input Parameters:
- **Voltage**: 3.0 - 4.2 V (nominal range)
- **Current**: 0 - 200 A
- **Temperature**: -20 to 60 °C
- **Charge Cycles**: Number of charge cycles
- **Battery Age**: Age in months

### About:
ML-powered system for predicting EV battery 
health and remaining useful life.
"""

# ============================================================================
# PERFORMANCE REQUIREMENTS
# ============================================================================

MAX_PREDICTION_TIME_MS = 100  # Milliseconds
MAX_MODEL_SIZE_MB = 10  # Megabytes

# ============================================================================
# LOGGING AND DEBUG
# ============================================================================

DEBUG_MODE = False  # Set to True for verbose logging
LOG_PREDICTIONS = True  # Set to True to log all predictions
LOG_FILE = 'predictions.log'

# ============================================================================
# FEATURE IMPORTANCE (from trained model)
# ============================================================================

# Expected feature importance order:
# 1. voltage (influence on degradation)
# 2. battery_age_months (calendar aging)
# 3. charge_cycles (cycle-induced wear)
# 4. temperature (thermal effects)
# 5. current (electrical stress)

FEATURE_NAMES = [
    'voltage',
    'current',
    'temperature',
    'charge_cycles',
    'battery_age_months'
]

# ============================================================================
# FUTURE ENHANCEMENTS
# ============================================================================

# IoT Integration (Future)
IOT_ENABLED = False
IOT_PLATFORM = "ESP32"  # Planned
IOT_SAMPLING_INTERVAL = 300  # Seconds

# Cloud Integration (Future)
CLOUD_ENABLED = False
CLOUD_PROVIDER = "AWS"  # Planned
CLOUD_REGION = "us-east-1"  # Planned

# Database Integration (Future)
DATABASE_ENABLED = False
DATABASE_TYPE = "PostgreSQL"  # Planned

# ============================================================================
# SYSTEM INFO
# ============================================================================

SYSTEM_NAME = "EV Battery Health & Life Prediction System"
SYSTEM_VERSION = "1.0 (MVP)"
SYSTEM_TYPE = "Machine Learning Application"
PYTHON_MIN_VERSION = "3.10"
PROJECT_YEAR = 2026

# ============================================================================
# HELP AND DOCUMENTATION
# ============================================================================

DOCUMENTATION_URL = "https://github.com/yourname/ev-battery-ml"
GITHUB_REPO = "ev-battery-ml"
AUTHOR = "Your Name"

# Feature descriptions for UI tooltips
FEATURE_DESCRIPTIONS = {
    'voltage': 'Battery voltage in volts (3.0-4.2V typical for Li-ion)',
    'current': 'Current draw in amperes during operation',
    'temperature': 'Operating temperature in Celsius (-20 to 60°C typical)',
    'charge_cycles': 'Total number of charge/discharge cycles completed',
    'battery_age_months': 'Age of the battery in months since manufacture'
}

# ============================================================================
# UNIT CONVERSIONS (if needed in future)
# ============================================================================

VOLTAGE_UNIT = 'V'
CURRENT_UNIT = 'A'
TEMPERATURE_UNIT = '°C'
TIME_UNIT = 'months'
SOH_UNIT = '%'
