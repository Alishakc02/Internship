import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.title("Insurance Premium Category Predictor")
st.markdown("Enter your details below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox("Are you a smoker?", options=[True, False])
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox(
    "Occupation",
    ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
)

if st.button("Predict Premium Category"):

    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(API_URL, json=input_data, timeout=10)

        st.write("Status Code:", response.status_code)
        st.write("Raw Response:", response.text)

        if response.status_code == 200:
            result = response.json()
            st.write("Parsed JSON:", result)

            # Try common key names in case the API doesn't use "predicted_category"
            prediction = (
                result.get("predicted_category")
                if isinstance(result, dict) else None
            )
            if prediction is None and isinstance(result, dict):
                prediction = (
                    result.get("prediction")
                    or result.get("category")
                    or result.get("response")
                )

            if prediction is not None:
                st.success(f"Predicted Insurance Premium Category: **{prediction}**")
            else:
                st.warning(
                    "✅ Got a 200 response, but couldn't find a 'predicted_category' key. "
                    "Check the 'Parsed JSON' output above to see the actual keys returned, "
                    "then tell me the correct key name so I can fix this line."
                )

        else:
            st.error(f"API Error {response.status_code}: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error(
            "❌ Could not connect to the FastAPI server. "
            "Make sure Uvicorn is running and the server is reachable at:\n\n"
            f"`{API_URL}`"
        )
    except requests.exceptions.Timeout:
        st.error("⏱️ Request to the API timed out. The server may be slow or unreachable.")
    except requests.exceptions.RequestException as e:
        st.error(f"❌ Request failed: {e}")
    except ValueError:
        st.error("❌ Could not parse the API response as JSON. See raw response above.")
    except Exception as e:
        st.error(f"❌ Unexpected error: {e}")