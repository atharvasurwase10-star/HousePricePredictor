# California House Price Prediction 🏡

An end-to-end Machine Learning project that predicts California house prices using multiple regression algorithms and a deployed Streamlit web application.

## 🚀 Live Demo

[Open House Price Predictor](https://housepricepredictor-fgddvwdplbcv5qsiypqjbv.streamlit.app/)

## 📌 Project Overview

This project uses the California Housing dataset to predict median house values based on various housing and demographic features.

The project covers the complete Machine Learning workflow, from data exploration and preprocessing to model training, evaluation, hyperparameter tuning, and deployment.

## 🛠️ Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## 🤖 Machine Learning Algorithms

The following regression algorithms were implemented and compared:

1. Linear Regression
2. Ridge Regression
3. Lasso Regression
4. Decision Tree Regressor
5. Random Forest Regressor
6. K-Nearest Neighbors
7. Support Vector Regression
8. Gradient Boosting Regressor
9. AdaBoost Regressor
10. Extra Trees Regressor

**Final Model:** Random Forest Regressor

Hyperparameter tuning was performed using GridSearchCV.

## 📊 Evaluation Metrics

Models were evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

## 📂 Project Structure

```text
HousePricePredictor/
│
├── House_Price_Prediction.ipynb
├── app.py
├── house_price_model.pkl
├── requirements.txt
└── README.md
```

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/atharvasurwase10-star/HousePricePredictor.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## 📈 Dataset

California Housing Dataset from Scikit-learn.

## 👨‍💻 Author
Atharva surwase

Atharva Surwase

[GitHub Profile](https://github.com/atharvasurwase10-star)
