# 🍕 Swiggy Sales Analysis & Prediction

A comprehensive data analysis and machine learning project for analyzing Swiggy restaurant sales data and predicting order prices using predictive models.

---

## 📋 Table of Contents
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [How to Run](#-how-to-run)
- [Project Components](#-project-components)
- [Data Analysis](#-data-analysis)
- [Machine Learning Models](#-machine-learning-models)
- [Usage Guide](#-usage-guide)

---

## ✨ Features

✅ **Data Analysis & Visualization**
- 📊 Monthly, Daily, Weekly, and Quarterly Revenue Trends
- 🗺️ Revenue Analysis by State and City (Top 5)
- 🥗 Veg vs Non-Veg Revenue Contribution Analysis
- 📈 Statistical Summaries and Correlations

🤖 **Machine Learning Models**
- Linear Regression
- Random Forest Regressor
- Decision Tree Regressor
- Hyperparameter Tuning with GridSearchCV

🎯 **Interactive Prediction App**
- Streamlit-based web application
- Real-time price predictions
- User-friendly interface

---

## 📂 Project Structure

```
Swiggy Sales Analysis/
│
├── 📓 Swiggy Sales Analysis.ipynb    # Main Jupyter Notebook with analysis & models
├── 🐍 app.py                         # Streamlit web application
├── 📝 requirements.txt                # Python dependencies
├── 📖 README.md                       # This file
├── 📄 filestructure.txt              # Additional file structure info
│
└── 📊 Generate Files (when you run):
    ├── swiggy_model.pkl              # Trained ML model (saved)
    └── swiggy_data.xlsx              # Input data file (required)
```

---

## 🔧 Requirements

All dependencies are listed in `requirements.txt`:

| Package | Version | Purpose |
|---------|---------|---------|
| **pandas** | 2.1.4 | Data manipulation & analysis |
| **numpy** | 1.24.3 | Numerical computations |
| **matplotlib** | 3.8.2 | Static visualization |
| **seaborn** | 0.13.0 | Statistical visualization |
| **plotly** | 5.18.0 | Interactive charts |
| **scikit-learn** | 1.3.2 | Machine Learning models |
| **joblib** | 1.3.2 | Model serialization |
| **openpyxl** | 3.1.2 | Excel file handling |
| **streamlit** | 1.28.1 | Web application framework |

---

## 📥 Installation

### Step 1️⃣: Clone or Download the Project
```bash
# Navigate to project directory
cd "Swiggy Sales Analysis"
```

### Step 2️⃣: Create Virtual Environment (Optional but Recommended)
```bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3️⃣: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4️⃣: Prepare Data
- Ensure you have `swiggy_data.xlsx` file in the project directory
- This file should contain your Swiggy sales data

---

## 🚀 How to Run

### Option 1️⃣: Run Jupyter Notebook (Analysis & Training)
```bash
jupyter notebook "Swiggy Sales Analysis.ipynb"
```
Then click on **Cell → Run All** to execute the entire analysis and train models.

**Output**: Creates `swiggy_model.pkl` (trained model for predictions)

---

### Option 2️⃣: Run Streamlit Web App (Predictions)
```bash
streamlit run app.py
```
Then open your browser to: **http://localhost:8501**

---

### Option 3️⃣: Run Python Script
```bash
python app.py
```

---

## 🏗️ Project Components

### 📓 **Swiggy Sales Analysis.ipynb**
Complete Jupyter notebook containing:
- 📥 Data Loading & Exploration
- 📊 Exploratory Data Analysis (EDA)
- 📈 KPI Calculations (Total Sales, Avg Rating, etc.)
- 📉 Visualization & Charts
- 🤖 Machine Learning Model Building:
  - Linear Regression
  - Random Forest
  - Decision Tree
- ✅ Model Evaluation & Comparison
- 🔍 Hyperparameter Tuning
- 💾 Model Saving

### 🐍 **app.py**
Streamlit web application for:
- 🎯 Interactive predictions
- 📝 User input forms
- 🔮 Real-time price forecasting
- 🎨 User-friendly interface

### 📦 **requirements.txt**
Lists all Python packages needed for the project.

---

## 📊 Data Analysis

### 🔑 Key Metrics Calculated:
```
✓ Total Sales (INR)
✓ Average Rating
✓ Total Orders
✓ Average Order Value
✓ Total Rating Count
```

### 📈 Data Insights Include:
- 📅 **Monthly Trends** - Revenue patterns month-over-month
- 📆 **Daily Trends** - Revenue analysis by day of week
- 📊 **Quarterly Summary** - Sales, ratings, and orders per quarter
- 🌍 **Geographic Analysis** - Revenue by state and city
- 🍽️ **Food Category Analysis** - Veg vs Non-Veg revenue split
- 📍 **Top 5 Cities** - Highest revenue generating cities
- 📅 **Weekly Trends** - Week-by-week revenue patterns

---

## 🤖 Machine Learning Models

### 1️⃣ Linear Regression
- Simple baseline model
- Fast training & prediction
- Interpretable results

### 2️⃣ Random Forest Regressor
- Best performing model
- Handles non-linear relationships
- Robust to outliers
- Parameters: 200 estimators, max_depth=10

### 3️⃣ Decision Tree Regressor
- Easy to understand
- Individual feature importance
- max_depth=10 for preventing overfitting

### 📊 Model Performance:
All models are evaluated using:
- **RMSE** (Root Mean Squared Error)
- **R² Score** (Coefficient of Determination)

### 🔧 Hyperparameter Tuning:
RandomizedSearchCV is used to find optimal parameters:
```
Parameter Grid:
- n_estimators: [20, 50]
- max_depth: [5, 10]
```

---

## 💡 Usage Guide

### 🔍 **For Data Analysis:**
1. Open `Swiggy Sales Analysis.ipynb` in Jupyter Notebook
2. Run cells sequentially or use "Run All"
3. View charts and insights
4. Export visualizations if needed

### 🔮 **For Predictions:**
1. Run: `streamlit run app.py`
2. Fill in the input fields:
   - 📍 State, City, Location
   - 🏪 Restaurant Name
   - 🍲 Dish Name, Category
   - ⭐ Rating, Rating Count
   - 📅 YearMonth, Day Name
   - 💵 Price (INR)
3. Click **"Predict"** button
4. Get predicted price value

---

## 📝 Feature Engineering

The project includes advanced feature engineering:
- **price_per_rating**: Calculated as `Price (INR) / Rating Count`
- **Food Category**: Classified as Veg or Non-Veg based on dish name
- **Temporal Features**: Day, Month, Year extracted from Order Date
- **YearMonth**: Period-based grouping for trend analysis

---

## 🛠️ Preprocessing Pipeline

### 🔢 Numerical Features:
- Missing value imputation (Median strategy)
- StandardScaler normalization

### 🏷️ Categorical Features:
- Missing value imputation (Most frequent strategy)
- OneHotEncoder for categorical variables

---

## 📦 Model Persistence

The trained model is saved as:
```
swiggy_model.pkl
```

Using **joblib** for serialization, allowing quick loading and predictions without retraining.

---

## ⚠️ Important Notes

- ⚠️ **Data File Required**: Ensure `swiggy_data.xlsx` exists before running notebooks
- 🔄 **Model Training**: First run of the notebook will train and save the model
- 🎯 **Feature Matching**: app.py expects same features as training data
- 💾 **Model Size**: Trained model pickle file takes ~1-2 MB storage

---

## 🎯 Project Workflow

```
┌─────────────────────┐
│   swiggy_data.xlsx  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Data Loading & Exploration         │
│  (Jupyter Notebook)                 │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  EDA & Visualization                │
│  (Charts & Insights)                │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Feature Engineering                │
│  Data Preprocessing                 │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Model Training                     │
│  (LR, RF, DT)                       │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Hyperparameter Tuning              │
│  Save Best Model (swiggy_model.pkl) │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Web App Deployment (Streamlit)     │
│  Real-time Predictions              │
└─────────────────────────────────────┘
```

---

## 🎓 Learning Outcomes

✅ Data Collection & Exploration
✅ Exploratory Data Analysis (EDA)
✅ Data Visualization Techniques
✅ Feature Engineering
✅ Data Preprocessing & Pipelines
✅ Machine Learning Modeling
✅ Model Evaluation & Comparison
✅ Hyperparameter Tuning
✅ Model Persistence & Deployment
✅ Web Application Development

---

## 📞 Support & Troubleshooting

### ❌ Issue: `ModuleNotFoundError: No module named 'streamlit'`
**Solution**: Run `pip install -r requirements.txt`

### ❌ Issue: `FileNotFoundError: swiggy_data.xlsx`
**Solution**: Ensure data file exists in project directory

### ❌ Issue: `ModuleNotFoundError: No module named 'swiggy_model.pkl'`
**Solution**: Run the notebook first to train and save the model

### ❌ Issue: Port 8501 already in use
**Solution**: Run `streamlit run app.py --server.port 8502`

---

## 📚 Technologies Used

🔧 **Data Science Stack:**
- Python 3.x
- Pandas & NumPy
- Scikit-learn
- Matplotlib & Seaborn
- Plotly

🌐 **Web Framework:**
- Streamlit

📊 **Analysis & Visualization:**
- Jupyter Notebook
- Interactive charts

---

## 🏆 Best Practices Implemented

✨ Modular code structure
✨ Comprehensive EDA
✨ Robust preprocessing pipeline
✨ Model comparison & evaluation
✨ Hyperparameter optimization
✨ Interactive web interface
✨ Clear documentation
✨ Feature engineering

---

## 📄 License

This project is open for educational and commercial use.

---

## 📮 Version Info

- **Last Updated**: March 2026
- **Python Version**: 3.8+
- **Status**: ✅ Fully Functional

---

**Happy Analyzing! 🎉**

For questions or improvements, feel free to modify and enhance this project! 🚀
