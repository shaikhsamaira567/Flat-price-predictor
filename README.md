# 🏡 House Price Prediction | Streamlit + Machine Learning

An interactive web application that estimates a house price using a trained **Linear Regression** model. Users enter the property's area and number of bedrooms, and the application displays the predicted price in lakhs.

## ✨ Project overview

This project demonstrates an end-to-end beginner-friendly machine learning workflow:

- Load and explore a house price dataset.
- Separate the input features and target variable.
- Split the data into training and testing sets.
- Train a Linear Regression model.
- Save the trained model using Joblib.
- Load the saved model in a Streamlit application.
- Generate predictions from user-provided inputs.

## 🧠 Model details

| Item | Details |
|---|---|
| Problem type | Regression |
| Algorithm | Linear Regression |
| Target variable | `Price_Lakhs` |
| Input features | `Area_sqft`, `Bedrooms` |
| Dataset size | 180 records |
| Train-test split | 70:30 |
| Random state | 42 |
| Model file | `model.joblib` |

The Streamlit app uses the dumped model from the notebook. It does not train a new model when a user opens the application.

## 📁 Repository structure

Keep these files together in the root of your GitHub repository:

```text
house-price-prediction/
│
├── app.py
├── model.joblib
├── requirements.txt
├── README.md
├── 01_house_prices_clean - 01_house_prices_clean.csv
└── Flat_File_Prediction.ipynb
```

The CSV and notebook are useful for documenting the project, but the deployed app needs `app.py`, `requirements.txt`, and `model.joblib`.

> **Important:** The model file must be named exactly `model.joblib` and placed in the same folder as `app.py`.

## 🛠️ Tools and technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Git and GitHub

## 🚀 Run the application locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

Replace the URL with your own GitHub repository URL.

### 2. Create and activate a virtual environment (recommended)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Add the trained model

Copy your dumped model into the project folder and name it:

```text
model.joblib
```

### 5. Start the Streamlit app

```bash
streamlit run app.py
```

The application will open in your browser. If it does not open automatically, use the local URL shown in the terminal.

## ☁️ Deploy on Streamlit Community Cloud

1. Create a GitHub repository for this project.
2. Upload `app.py`, `requirements.txt`, `README.md`, and `model.joblib`.
3. Make sure `model.joblib` is in the repository root, alongside `app.py`.
4. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
5. Sign in using your GitHub account.
6. Select **Create app** and choose your repository, branch, and `app.py` as the main file.
7. Select **Deploy**.
8. Wait for the app to build. Streamlit will install the packages listed in `requirements.txt`.
9. Open the generated public app URL and test a prediction.

## 📌 Input details

| Input | Description |
|---|---|
| Area (sq. ft.) | Property area |
| Bedrooms | Number of bedrooms |

The input controls initially use the ranges represented in the supplied dataset: 650–1,800 sq. ft. and 1–4 bedrooms.

## ⚠️ Notes

- The predicted price is an estimate produced by the trained model, not a formal property valuation.
- Predictions are most meaningful within the range and patterns represented by the training data.
- The app expects a model trained with the feature columns `Area_sqft` and `Bedrooms`, in that order.
- Scikit-learn model files can be version-sensitive. If loading fails after deployment, check the scikit-learn version used to create the model and align the deployment dependency with it.
- Only load trusted Joblib/model files. Pickle-based model formats can execute code during loading.

## 👩‍💻 Author

**YOUR NAME**

GitHub: [YOUR GITHUB PROFILE](https://github.com/YOUR-USERNAME)

---

*Created as a machine learning and deployment portfolio project.*
