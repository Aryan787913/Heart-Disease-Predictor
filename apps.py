import streamlit as st
import random
import numpy as np

# --- 1. CONFIGURATION AND UTILITY FUNCTIONS ---

# Function to set a professional and clean page layout
st.set_page_config(
    page_title="AI Multi-Disease Predictor",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Function to display the prediction result in a clear box
def display_prediction_result(prediction, confidence):
    """Displays the result with appropriate styling based on the prediction."""
    if prediction == "Positive":
        st.error(f"⚠️ **Prediction Result: POSITIVE**")
        st.markdown(f"**Confidence Score:** {confidence:.2f}%")
        st.warning("Please consult a medical professional for further diagnosis and testing.")
    else:
        st.success(f"✅ **Prediction Result: NEGATIVE**")
        st.markdown(f"**Confidence Score:** {confidence:.2f}%")
        st.info("The prediction suggests a low risk, but regular check-ups are always recommended.")

# --- 2. SIMULATED ML MODEL FUNCTIONS ---
# These functions simulate calling a pre-trained ML model.
# In a real project, you would replace these with joblib.load('model.pkl').predict(...)

def predict_diabetes(inputs):
    """Simulates a prediction for Diabetes based on input features."""
    # Logic is simplified: higher glucose/BMI increases positive chance
    risk_factor = (inputs['Glucose'] / 200.0) + (inputs['BMI'] / 50.0)
    
    if risk_factor > 1.2 and inputs['Age'] > 30:
        prediction = "Positive"
        confidence = 100 * (0.85 + 0.1 * random.random()) # High confidence
    else:
        prediction = "Negative"
        confidence = 100 * (0.8 + 0.15 * random.random()) # High confidence
        
    return prediction, confidence

def predict_heart_disease(inputs):
    """Simulates a prediction for Heart Disease."""
    # Logic is simplified: higher age/cholesterol increases positive chance
    risk_factor = (inputs['Age'] / 100.0) + (inputs['Cholesterol'] / 400.0)
    
    if risk_factor > 1.0 or inputs['Chest Pain Type'] == 3:
        prediction = "Positive"
        confidence = 100 * (0.8 + 0.1 * random.random())
    else:
        prediction = "Negative"
        confidence = 100 * (0.7 + 0.2 * random.random())
        
    return prediction, confidence

def predict_parkinsons(inputs):
    """Simulates a prediction for Parkinson's Disease."""
    # Logic is simplified: lower speech scores increase positive chance
    if inputs['NHR'] > 0.035 or inputs['HNR'] < 18.0:
        prediction = "Positive"
        confidence = 100 * (0.75 + 0.15 * random.random())
    else:
        prediction = "Negative"
        confidence = 100 * (0.8 + 0.1 * random.random())
        
    return prediction, confidence


# --- 3. UI FUNCTIONS FOR EACH DISEASE ---

def diabetes_prediction_page():
    """Renders input widgets and handles prediction logic for Diabetes."""
    st.header("Diabetes Prediction Model")
    st.markdown("Enter the patient's data below to predict the risk of Diabetes.")

    with st.form("diabetes_form"):
        # Layout inputs into two columns
        col1, col2, col3 = st.columns(3)

        # Column 1
        with col1:
            pregnancies = st.slider("Pregnancies", 0, 17, 3, help="Number of times pregnant.")
            glucose = st.number_input("Glucose Level (mg/dL)", 0, 200, 120, help="Plasma glucose concentration after 2 hours in an oral glucose tolerance test.")
        
        # Column 2
        with col2:
            blood_pressure = st.number_input("Blood Pressure (mmHg)", 0, 122, 70, help="Diastolic blood pressure.")
            skin_thickness = st.number_input("Skin Thickness (mm)", 0, 99, 20, help="Triceps skin fold thickness.")
            
        with col3:
            insulin = st.number_input("Insulin (mu U/ml)", 0, 846, 79, help="2-Hour serum insulin.")
            bmi = st.number_input("BMI (Body Mass Index)", 0.0, 67.1, 32.0, help="Calculated as weight in kg / (height in m)^2.")
            age = st.slider("Age", 21, 81, 30)

        # Submit button
        submit_button = st.form_submit_button("Predict Diabetes Risk")

    if submit_button:
        inputs = {
            'Pregnancies': pregnancies, 
            'Glucose': glucose, 
            'Blood Pressure': blood_pressure, 
            'Skin Thickness': skin_thickness, 
            'Insulin': insulin, 
            'BMI': bmi, 
            'Age': age
        }
        
        prediction, confidence = predict_diabetes(inputs)
        display_prediction_result(prediction, confidence)


def heart_disease_prediction_page():
    """Renders input widgets and handles prediction logic for Heart Disease."""
    st.header("Heart Disease Prediction Model")
    st.markdown("Enter the patient's data below to predict the risk of Heart Disease.")

    with st.form("heart_disease_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            age = st.slider("Age", 29, 77, 54)
            sex = st.selectbox("Sex", options=['Male', 'Female'], format_func=lambda x: 'Male' if x == 'Male' else 'Female')
            chest_pain_type = st.select_slider("Chest Pain Type (CPT)", options=[1, 2, 3, 4], help="1: Typical Angina, 2: Atypical Angina, 3: Non-Anginal Pain, 4: Asymptomatic")
            
        with col2:
            resting_bp = st.number_input("Resting Blood Pressure (mmHg)", 94, 200, 130)
            cholesterol = st.number_input("Serum Cholestoral (mg/dl)", 126, 564, 240)
            fasting_blood_sugar = st.selectbox("Fasting Blood Sugar > 120 mg/dl?", options=[0, 1], format_func=lambda x: 'Yes' if x == 1 else 'No')
            
        with col3:
            max_hr = st.number_input("Max Heart Rate Achieved (bpm)", 71, 202, 150)
            exercise_angina = st.selectbox("Exercise Induced Angina?", options=[0, 1], format_func=lambda x: 'Yes' if x == 1 else 'No')
            oldpeak = st.number_input("Oldpeak (ST depression)", 0.0, 6.2, 1.0, step=0.1)

        submit_button = st.form_submit_button("Predict Heart Disease Risk")

    if submit_button:
        inputs = {
            'Age': age, 
            'Sex': 1 if sex == 'Male' else 0,
            'Chest Pain Type': chest_pain_type,
            'Cholesterol': cholesterol
            # Other inputs can be added here
        }
        
        prediction, confidence = predict_heart_disease(inputs)
        display_prediction_result(prediction, confidence)


def parkinsons_prediction_page():
    """Renders input widgets and handles prediction logic for Parkinson's Disease."""
    st.header("Parkinson's Disease Prediction Model")
    st.markdown("Enter the patient's voice data metrics below to predict the risk of Parkinson's Disease.")

    # Note: These metrics are derived from vocal measurements (e.g., in the 'Parkinsons Telemonitoring' dataset)
    with st.form("parkinsons_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            fo_mean = st.number_input("Mean Fundamental Frequency (Hz)", 88.0, 260.0, 150.0, step=0.1, help="Average voice pitch.")
            mdvp_jitter = st.number_input("MDVP Jitter (%)", 0.001, 0.05, 0.005, step=0.0001, format="%.4f", help="Measure of fundamental frequency variation.")

        with col2:
            mdvp_shimmer = st.number_input("MDVP Shimmer (%)", 0.001, 0.03, 0.02, step=0.0001, format="%.4f", help="Measure of amplitude variation.")
            nhr = st.number_input("NHR (Noise-to-Harmonics Ratio)", 0.001, 0.1, 0.01, step=0.001, format="%.3f", help="Measure of noise in the vocal signal.")
        
        with col3:
            hpr = st.number_input("HNR (Harmonics-to-Noise Ratio)", 5.0, 35.0, 20.0, step=0.1, help="Measure of clear tonal components.")
            rpde = st.number_input("RPDE", 0.3, 0.7, 0.5, step=0.01, help="A non-linear dynamical complexity measure.")
            dfa = st.number_input("DFA", 0.5, 0.8, 0.7, step=0.01, help="Signal fractal scaling exponent.")

        submit_button = st.form_submit_button("Predict Parkinson's Risk")

    if submit_button:
        inputs = {
            'Fo_mean': fo_mean, 
            'MDVP_Jitter': mdvp_jitter, 
            'MDVP_Shimmer': mdvp_shimmer, 
            'NHR': nhr, 
            'HNR': hpr, 
            'RPDE': rpde, 
            'DFA': dfa
        }
        
        prediction, confidence = predict_parkinsons(inputs)
        display_prediction_result(prediction, confidence)

# --- 4. MAIN APP LOGIC AND SIDEBAR ---

def main():
    st.sidebar.title("Disease Selector")
    st.sidebar.markdown("Choose a predictive model to run:")
    
    # Use st.selectbox to act as the selection menu
    selected_disease = st.sidebar.selectbox(
        "Select Model",
        options=("Diabetes", "Heart Disease", "Parkinson's"),
        index=0 
    )

    st.title("👨‍⚕️ AI Multi-Disease Risk Prediction Dashboard")
    st.markdown("---")

    # Route to the selected page
    if selected_disease == "Diabetes":
        diabetes_prediction_page()
    elif selected_disease == "Heart Disease":
        heart_disease_prediction_page()
    elif selected_disease == "Parkinson's":
        parkinsons_prediction_page()

if __name__ == '__main__':
    main()