# Customer Churn Prediction API

A complete Machine Learning project that predicts whether a bank customer is likely to churn (leave) or not — from EDA all the way to deployment with FastAPI. Built in a production-ready style, meaning this isn't just a notebook, it's a fully structured pipeline.

## Overview

The project predicts customer churn probability based on demographic and financial data, using an Artificial Neural Network (ANN) built with TensorFlow/Keras, then exposed as a ready-to-use REST API.

## Project Structure

```
Churn-Classification-API/
│
├── artifacts/                 # Training outputs (model & preprocessor)
│   ├── churn-tuning/           # Keras Tuner results (Hyperparameter Search)
│   ├── best_model.keras        # Best model after tuning
│   └── preprocessor.joblib     # Data preprocessing pipeline
│
├── data/                      # Training data (churn2.csv)
│
├── notebooks/
│   └── notebook.ipynb          # Notebook with all EDA/training experiments
│
├── utils/
│   ├── config.py                # Project settings
│   ├── inference.py             # Prediction logic (loads model + runs inference)
│   ├── request.py               # Pydantic schema for input data
│   └── response.py              # Pydantic schema for output data
│
├── main.py                    # FastAPI application entry point
├── requirements.txt           # Required libraries
├── .env / .env.example        # Environment variables
└── .gitignore
```

## Workflow (from the notebook)

### 1. Data Loading & Exploration (EDA)
- Cleaned column names (lowercase + stripped spaces)
- Dropped non-predictive columns: `RowNumber`, `CustomerId`, `Surname`
- Checked for missing values and duplicates (none found)
- Visualized `Exited` distribution by `Geography` and `Gender`

### 2. Data Splitting
70% train / 30% test split, stratified to preserve class balance.

### 3. Handling Imbalanced Data
Used `compute_class_weight` instead of resampling, giving more weight to the minority class (customers who actually churned) during training.

### 4. Preprocessing Pipeline
A `ColumnTransformer` combining:
| Type | Columns | Processing |
|---|---|---|
| Numerical | `creditscore`, `age`, `tenure`, `balance`, `numofproducts`, `estimatedsalary` | `StandardScaler` |
| Categorical | `geography`, `gender` | `OneHotEncoder` |
| Ready | `hascrcard`, `isactivemember` | Passthrough |

The pipeline is saved as `preprocessor.joblib` so it can be reused during inference without repeating manual preprocessing.

### 5. Model Building & Improvement (ANN)
Three model versions were built in sequence to tackle overfitting:

| Version | Technique | Test Accuracy |
|---|---|---|
| Baseline | 5 Dense layers (256→16) | 80.3% |
| Improved | Added `Dropout(0.5)` | 82.8% |
| Improved | Replaced Dropout with `L2 Regularization` | 82.9% |

### 6. Hyperparameter Tuning
Used `keras-tuner` (`RandomSearch`) to search for the best number of units and dropout rate across two Dense layers, with `EarlyStopping` to prevent overfitting.

**Final result: Test Accuracy ≈ 83.4%**

### 7. Saving the Model
The best model was saved as `best_model.keras` inside the `artifacts/` folder, ready for deployment.

## The API (main.py + utils)

The project follows a clean separation of concerns:
- **`request.py`**: Defines the shape of incoming data (Pydantic model)
- **`response.py`**: Defines the shape of the response
- **`inference.py`**: Loads the model and preprocessor, runs the prediction
- **`config.py`**: General project settings (paths, variables...)
- **`main.py`**: Defines FastAPI endpoints and ties everything together

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up environment variables
cp .env.example .env

# 3. Run the server
uvicorn main:app --reload
```
Once running, you'll find the Swagger UI at:
```
http://127.0.0.1:8000/docs
```

## Tech Stack
- **Data**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Preprocessing**: Scikit-learn (Pipeline, ColumnTransformer)
- **Modeling**: TensorFlow / Keras, Keras Tuner
- **Deployment**: FastAPI, Pydantic, Uvicorn, Joblib
