
import streamlit as st
import pandas as pd
import joblib

# --------------------------------
# 1. Website Configuration
# --------------------------------

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# --------------------------------
# 2. Load Trained Model
# --------------------------------

@st.cache_resource
def load_model():
    return joblib.load("house_price_trained_models_compressed.pkl")

model_bundle = load_model()
model = model_bundle["regression_model"]

# --------------------------------
# 3. Website Heading
# --------------------------------

st.title("🏠 House Price Prediction System")

st.write(
    "Enter house details below to predict "
    "its estimated sale price using Machine Learning."
)

st.divider()

# --------------------------------
# 4. House Information Form
# --------------------------------

with st.form("house_form"):

    st.subheader("House Information")

    col1, col2, col3 = st.columns(3)

    # Column 1
    with col1:

        bedrooms = st.number_input(
            "Bedrooms", 1, 20, 3
        )

        bathrooms = st.number_input(
            "Bathrooms", 0.0, 15.0, 2.0, step=0.5
        )

        sqft_living = st.number_input(
            "Living Area (sqft)", 300, 15000, 1800
        )

        sqft_lot = st.number_input(
            "Lot Area (sqft)", 500, 1000000, 5000
        )

        floors = st.number_input(
            "Floors", 1.0, 4.0, 1.0, step=0.5
        )

        waterfront = st.selectbox(
            "Waterfront", [0, 1]
        )

        view = st.selectbox(
            "View Rating", [0, 1, 2, 3, 4, 5]
        )

        condition = st.selectbox(
            "Condition", [1, 2, 3, 4, 5]
        )

    # Column 2
    with col2:

        grade = st.number_input(
            "Grade", 1, 13, 7
        )

        sqft_above = st.number_input(
            "Area Above Ground", 300, 15000, 1500
        )

        sqft_basement = st.number_input(
            "Basement Area", 0, 5000, 300
        )

        yr_built = st.number_input(
            "Year Built", 1800, 2026, 2000
        )

        yr_renovated = st.number_input(
            "Year Renovated (0 if none)", 0, 2026, 0
        )

        zipcode = st.number_input(
            "ZIP Code", 98001, 98199, 98052
        )

        lat = st.number_input(
            "Latitude", 47.0, 48.0, 47.5,
            format="%.5f"
        )

        long = st.number_input(
            "Longitude", -123.0, -121.0, -122.2,
            format="%.5f"
        )

    # Column 3
    with col3:

        sqft_living15 = st.number_input(
            "Nearby Living Area", 300, 15000, 1800
        )

        sqft_lot15 = st.number_input(
            "Nearby Lot Area", 500, 1000000, 5000
        )

        sale_year = st.number_input(
            "Sale Year", 2014, 2026, 2015
        )

        sale_month = st.selectbox(
            "Sale Month", list(range(1, 13)), index=4
        )

    submit = st.form_submit_button(
        "Predict House Price"
    )

# --------------------------------
# 5. Price Prediction
# --------------------------------

if submit:

    # Feature Engineering
    house_age = sale_year - yr_built

    is_renovated = 1 if yr_renovated > 0 else 0

    if is_renovated:
        years_since_renovation = sale_year - yr_renovated
    else:
        years_since_renovation = 0

    # Create Input DataFrame
    input_data = pd.DataFrame([{

        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "view": view,
        "condition": condition,
        "grade": grade,
        "sqft_above": sqft_above,
        "sqft_basement": sqft_basement,
        "yr_built": yr_built,
        "yr_renovated": yr_renovated,
        "zipcode": zipcode,
        "lat": lat,
        "long": long,
        "sqft_living15": sqft_living15,
        "sqft_lot15": sqft_lot15,
        "sale_year": sale_year,
        "sale_month": sale_month,
        "house_age": house_age,
        "is_renovated": is_renovated,
        "years_since_renovation": years_since_renovation

    }])

    # Arrange Features in Correct Order
    input_data = input_data[
        model_bundle["feature_columns"]
    ]

    # Predict Price
    prediction = model.predict(input_data)[0]

    # --------------------------------
    # 6. Display Prediction Result
    # --------------------------------

    st.success("Prediction completed successfully!")

    st.subheader("Estimated House Price")

    st.title(f"${prediction:,.2f}")

    st.caption(
        "This is an estimated price generated "
        "by your trained Machine Learning model."
    )

# --------------------------------
# 7. Footer
# --------------------------------

st.divider()

st.caption(
    "House Price Prediction | PAI Semester Project"
)
