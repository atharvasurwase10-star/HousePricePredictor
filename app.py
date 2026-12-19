
import streamlit as st
import pandas as pd
import joblib

# 1. Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# 2. Load trained model
model = joblib.load("house_price_model.pkl")

# 3. Initialize prediction history
if "history" not in st.session_state:
    st.session_state.history = []

# 4. Sidebar
st.sidebar.title("🏡 House Predictor")
st.sidebar.write("Machine Learning Project")
st.sidebar.divider()

st.sidebar.subheader("About")

st.sidebar.write(
    "This application predicts California house "
    "values using a trained Random Forest Regressor."
)

st.sidebar.write("Model: Random Forest")
st.sidebar.write("Dataset: California Housing")

# 5. Main heading
st.title("🏠 California House Price Prediction")

st.write(
    "Enter the property details below to estimate its value."
)

st.divider()

# 6. Input form
with st.form("prediction_form"):

    st.subheader("Property Details")

    col1, col2 = st.columns(2)

    with col1:

        MedInc = st.number_input(
            "Median Income",
            min_value=0.49,
            max_value=15.01,
            value=5.0
        )

        HouseAge = st.number_input(
            "House Age",
            min_value=1.0,
            max_value=52.0,
            value=20.0
        )

        AveRooms = st.number_input(
            "Average Rooms",
            min_value=0.8,
            max_value=142.0,
            value=5.0
        )

        AveBedrms = st.number_input(
            "Average Bedrooms",
            min_value=0.3,
            max_value=35.0,
            value=1.0
        )

    with col2:

        Population = st.number_input(
            "Population",
            min_value=3.0,
            max_value=35683.0,
            value=1000.0
        )

        AveOccup = st.number_input(
            "Average Occupancy",
            min_value=0.6,
            max_value=1244.0,
            value=3.0
        )

        Latitude = st.number_input(
            "Latitude",
            min_value=32.5,
            max_value=42.0,
            value=34.0
        )

        Longitude = st.number_input(
            "Longitude",
            min_value=-125.0,
            max_value=-114.0,
            value=-118.0
        )

    submit = st.form_submit_button(
        "🔍 Predict House Price",
        use_container_width=True
    )

# 7. Make prediction
if submit:

    input_data = pd.DataFrame([{
        "MedInc": MedInc,
        "HouseAge": HouseAge,
        "AveRooms": AveRooms,
        "AveBedrms": AveBedrms,
        "Population": Population,
        "AveOccup": AveOccup,
        "Latitude": Latitude,
        "Longitude": Longitude
    }])

    prediction = model.predict(input_data)[0]

    price = prediction * 100000

    # Display prediction
    st.divider()

    st.subheader("Prediction Result")

    st.success(
        f"Estimated House Value: ${price:,.2f}"
    )

    st.info(
        "This is an estimated value generated "
        "by the Machine Learning model."
    )

    # 8. Save prediction to history
    st.session_state.history.append({

        "Median Income": MedInc,
        "House Age": HouseAge,
        "Average Rooms": AveRooms,
        "Average Bedrooms": AveBedrms,
        "Population": Population,
        "Average Occupancy": AveOccup,
        "Latitude": Latitude,
        "Longitude": Longitude,
        "Predicted Price ($)": round(price, 2)

    })

# 9. Display prediction history
st.divider()

st.subheader("📊 Prediction History")

if st.session_state.history:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    st.write(
        f"Total Predictions: {len(history_df)}"
    )

    # Clear history button
    if st.button("🗑️ Clear Prediction History"):

        st.session_state.history = []

        st.rerun()

else:

    st.info("No predictions made yet.")

# 10. Footer
st.divider()

st.caption(
    "Built with Python, Scikit-learn, "
    "Random Forest Regressor and Streamlit."
)
