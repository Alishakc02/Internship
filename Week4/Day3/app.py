import streamlit as st
import pandas as pd
import joblib


# ==========================================
# Load Model
# ==========================================

model = joblib.load("best_model.pkl")


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)


# ==========================================
# Title
# ==========================================

st.title("📊 Customer Churn Prediction")

st.write(
    "Enter customer information to predict whether "
    "the customer is likely to churn."
)

st.divider()


# ==========================================
# Customer Information
# ==========================================

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=30,
    step=1
)


gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)


tenure = st.number_input(
    "Tenure (months)",
    min_value=0,
    max_value=100,
    value=12,
    step=1
)


monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    max_value=1000.0,
    value=50.0,
    step=1.0
)


# ==========================================
# Encode Gender
# ==========================================

if gender == "Female":
    gender_encoded = 1
else:
    gender_encoded = 0


# ==========================================
# Prediction Button
# ==========================================

if st.button("🔮 Predict Churn", use_container_width=True):

    # Create DataFrame
    input_data = pd.DataFrame({
        "Age": [age],
        "Gender": [gender_encoded],
        "Tenure": [tenure],
        "MonthlyCharges": [monthly_charges]
    })

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Get probability
    probabilities = model.predict_proba(input_data)[0]

    no_churn_probability = probabilities[0]
    churn_probability = probabilities[1]


    # ======================================
    # Display Customer Input
    # ======================================

    st.divider()

    st.subheader("Customer Information")

    st.dataframe(
        input_data,
        use_container_width=True,
        hide_index=True
    )


    # ======================================
    # Display Prediction
    # ======================================

    st.subheader("Prediction")


    if prediction == 1:

        st.error(
            "⚠️ Customer is likely to churn."
        )

    else:

        st.success(
            "✅ Customer is unlikely to churn."
        )


    # ======================================
    # Display Probabilities
    # ======================================

    st.write(
        f"**Churn Probability:** "
        f"{churn_probability * 100:.2f}%"
    )

    st.write(
        f"**No Churn Probability:** "
        f"{no_churn_probability * 100:.2f}%"
    )


    # ======================================
    # Probability Progress Bar
    # ======================================

    st.write("### Churn Risk")

    st.progress(float(churn_probability))


    # ======================================
    # Raw Prediction
    # ======================================

    with st.expander("🔍 View Raw Prediction"):

        st.write("Prediction value:", prediction)

        st.write(
            "0 = No Churn | 1 = Churn"
        )