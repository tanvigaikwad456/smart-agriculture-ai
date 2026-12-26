
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Smart Agriculture AI",
    page_icon="🌱",
    layout="wide"
)

# Load trained model
model = joblib.load("models/crop_model.pkl")


# Crop information database
crop_details = {
    "rice": {
        "description": "Rice is a cereal crop commonly grown in warm and humid conditions.",
        "season": "Kharif",
        "guidance": "Monitor water availability and use soil-test-based nutrient management."
    },
    "maize": {
        "description": "Maize is a versatile cereal crop used for food, feed, and industry.",
        "season": "Kharif / Rabi",
        "guidance": "Maintain suitable soil moisture and balanced nutrients."
    },
    "cotton": {
        "description": "Cotton is an important commercial fiber crop.",
        "season": "Kharif",
        "guidance": "Monitor pests and maintain appropriate soil moisture."
    },
    "mango": {
        "description": "Mango is a tropical fruit crop grown in warm climates.",
        "season": "Perennial",
        "guidance": "Consider local variety suitability, drainage, and orchard management."
    },
    "banana": {
        "description": "Banana is a tropical fruit crop requiring warm conditions.",
        "season": "Perennial",
        "guidance": "Monitor water availability and soil nutrient balance."
    },
    "apple": {
        "description": "Apple is a fruit crop generally suited to cooler climates.",
        "season": "Perennial",
        "guidance": "Check local climate and variety suitability before planting."
    },
    "grapes": {
        "description": "Grapes are a fruit crop grown for fresh consumption and processing.",
        "season": "Perennial",
        "guidance": "Good drainage and careful disease monitoring are important."
    },
    "coffee": {
        "description": "Coffee is a plantation crop grown in suitable tropical conditions.",
        "season": "Perennial",
        "guidance": "Consider local climate, shade, and soil drainage."
    },
    "chickpea": {
        "description": "Chickpea is a pulse crop and an important source of protein.",
        "season": "Rabi",
        "guidance": "Avoid excessive irrigation and consider soil nutrient balance."
    },
    "kidneybeans": {
        "description": "Kidney bean is a pulse crop grown for its edible seeds.",
        "season": "Kharif",
        "guidance": "Monitor moisture and avoid waterlogged soil."
    },
    "pigeonpeas": {
        "description": "Pigeon pea is a pulse crop commonly grown in tropical regions.",
        "season": "Kharif",
        "guidance": "Consider drainage and local rainfall patterns."
    },
    "mothbeans": {
        "description": "Moth bean is a pulse crop adapted to dry regions.",
        "season": "Kharif",
        "guidance": "Consider local drought conditions and soil moisture."
    },
    "mungbean": {
        "description": "Mung bean is a short-duration pulse crop.",
        "season": "Kharif / Summer",
        "guidance": "Monitor soil moisture and crop health."
    },
    "blackgram": {
        "description": "Black gram is a pulse crop used in many Indian dishes.",
        "season": "Kharif",
        "guidance": "Avoid waterlogging and maintain suitable soil conditions."
    },
    "lentil": {
        "description": "Lentil is a pulse crop commonly cultivated during cooler seasons.",
        "season": "Rabi",
        "guidance": "Monitor moisture and manage weeds."
    },
    "pomegranate": {
        "description": "Pomegranate is a fruit crop suited to warm, relatively dry climates.",
        "season": "Perennial",
        "guidance": "Monitor irrigation and drainage."
    },
    "orange": {
        "description": "Orange is a citrus fruit crop grown in suitable subtropical conditions.",
        "season": "Perennial",
        "guidance": "Check local variety suitability and soil drainage."
    },
    "papaya": {
        "description": "Papaya is a tropical fruit crop that grows in warm conditions.",
        "season": "Perennial",
        "guidance": "Avoid waterlogged soil and monitor plant health."
    },
    "coconut": {
        "description": "Coconut is a tropical plantation crop.",
        "season": "Perennial",
        "guidance": "Consider local rainfall, water availability, and soil conditions."
    },
    "watermelon": {
        "description": "Watermelon is a warm-season fruit crop.",
        "season": "Summer",
        "guidance": "Maintain suitable moisture and monitor fruit development."
    },
    "muskmelon": {
        "description": "Muskmelon is a warm-season fruit crop.",
        "season": "Summer",
        "guidance": "Consider soil drainage and moisture management."
    },
    "jute": {
        "description": "Jute is a commercial fiber crop grown in warm, humid conditions.",
        "season": "Kharif",
        "guidance": "Consider local rainfall and suitable soil conditions."
    }
}

# Title
st.title("🌱 Smart Agriculture AI")
st.subheader("AI-Based Crop Recommendation System")

st.write(
    "Enter the soil and environmental conditions "
    "to get a machine-learning-based crop suggestion."
)

# Input form
st.header("Enter Soil and Weather Details")

with st.form("crop_form"):

    col1, col2 = st.columns(2)

    with col1:
        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0.0,
            max_value=200.0,
            value=50.0
        )

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0.0,
            max_value=200.0,
            value=50.0
        )

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0.0,
            max_value=250.0,
            value=50.0
        )

        temperature = st.number_input(
            "Temperature (°C)",
            min_value=0.0,
            max_value=50.0,
            value=25.0
        )

    with col2:
        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=60.0
        )

        ph = st.number_input(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            max_value=500.0,
            value=100.0
        )

    submit = st.form_submit_button(
        "🌾 Recommend Crop"
    )

# Prediction
if submit:

    input_data = pd.DataFrame(
        [[
            nitrogen,
            phosphorus,
            potassium,
            temperature,
            humidity,
            ph,
            rainfall
        ]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    
    # Predict crop
    prediction = model.predict(input_data)
    probabilities = model.predict_proba(input_data)[0]

    predicted_crop = prediction[0]
    confidence = max(probabilities) * 100

    details = crop_details.get(
        predicted_crop,
        {
            "description": "Information unavailable.",
            "season": "Not specified",
            "guidance": "Consult a local agricultural expert."
        }
    )

    # Dashboard result
    st.success("Crop Recommendation Completed!")

    st.divider()

    # Main result card
    st.subheader("🌱 AI Crop Recommendation")

    st.markdown(f"## {predicted_crop.capitalize()}")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Top Prediction Probability",
            f"{confidence:.2f}%"
        )

    with col2:
        st.metric(
            "Growing Season",
            details["season"]
        )

    with col3:
        st.metric(
            "Soil pH",
            f"{ph:.2f}"
        )

    st.divider()

    # Crop details
    st.subheader("🌾 Crop Information")

    st.write(details["description"])

    st.info(details["guidance"])

    # Top 3 crop predictions
    st.subheader("🤖 Top 3 Model Predictions")

    class_names = model.classes_

    probability_df = pd.DataFrame({
        "Crop": class_names,
        "Probability (%)": probabilities * 100
    })

    probability_df = probability_df.sort_values(
        by="Probability (%)",
        ascending=False
    ).head(3)

    st.bar_chart(
        probability_df.set_index("Crop")
    )

    st.dataframe(
        probability_df,
        use_container_width=True,
        hide_index=True
    )

    # Soil dashboard
    st.subheader("📊 Soil Nutrient Dashboard")

    nutrient_data = pd.DataFrame({
        "Nutrient": ["Nitrogen", "Phosphorus", "Potassium"],
        "Value": [nitrogen, phosphorus, potassium]
    })

    st.bar_chart(
        nutrient_data.set_index("Nutrient")
    )

    # Environmental conditions
    st.subheader("🌤️ Environmental Conditions")

    environment_data = pd.DataFrame({
        "Parameter": [
            "Temperature",
            "Humidity",
            "Rainfall"
        ],
        "Value": [
            temperature,
            humidity,
            rainfall
        ]
    })

    st.bar_chart(
        environment_data.set_index("Parameter")
    )

    st.warning(
        "The prediction probabilities are model outputs, not guaranteed "
        "real-world crop success probabilities. Validate recommendations "
        "using local soil testing and agricultural expertise."
    )
   


    st.info(
        "This is a machine-learning suggestion based on "
        "the dataset. Actual crop suitability also depends "
        "on local conditions and expert agricultural advice."
    )
