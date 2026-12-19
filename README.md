# 🏡 House Price Prediction

## 📌 Project Overview

This project uses Machine Learning to predict house prices based on property features from the King County House Sales dataset.

The goal is to build a model that estimates house prices using information such as bedrooms, bathrooms, living area, location, house condition, and other property details.

## 🎯 Objectives

- Analyze and explore house sales data.
- Perform data preprocessing and cleaning.
- Apply feature engineering.
- Train Machine Learning models.
- Evaluate model performance.
- Predict house prices using user-provided inputs.
- Deploy the prediction application using Streamlit.

## 📊 Dataset

**Dataset:** King County House Sales Dataset

- Total records: 21,613
- Total columns: 21
- Contains residential property sales information.

### Important Features

- Bedrooms
- Bathrooms
- Square footage of living area
- Lot size
- Floors
- Waterfront
- View
- House condition
- Construction grade
- Year built
- Year renovated
- ZIP code
- Latitude and longitude

## 🤖 Machine Learning

The project includes:

- Data preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Regression Model
- Classification Model
- Model Evaluation

A Random Forest Regressor is used for house price prediction.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Streamlit
- Google Colab
- GitHub

## 📁 Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── requirements.txt
├── house_price_trained_models_compressed.pkl
└── README.md
```

## 🚀 Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/farooqibilal73-coder/House-Price-Prediction.git
```

### 2. Open the Project Folder

```bash
cd House-Price-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

## 🌐 Deployment

The application is designed for deployment using **Streamlit Community Cloud**.

Repository:  
https://github.com/farooqibilal73-coder/House-Price-Prediction

## 👨‍💻 Author

**Bilal Farooqi**

GitHub: [farooqibilal73-coder](https://github.com/farooqibilal73-coder)

## 📌 Conclusion

This project demonstrates how Machine Learning can be used to estimate residential property prices using historical housing data. It combines data analysis, feature engineering, model training, and a Streamlit-based application into one project.
