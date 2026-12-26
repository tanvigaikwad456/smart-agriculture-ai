<div align="center">

# 🌱 Smart Agriculture AI

### AI-Based Crop Recommendation System

A Machine Learning web application that recommends suitable crops based on soil nutrients and environmental conditions.

</div>

---

## 📌 About the Project

Smart Agriculture AI is a Python-based Machine Learning project designed to help users identify suitable crops based on soil and environmental parameters.

The application uses a trained classification model to predict a crop from input values such as Nitrogen, Phosphorus, Potassium, temperature, humidity, soil pH, and rainfall.

The system also provides crop information, growing season guidance, prediction probabilities, and interactive data visualizations.

## 🎯 Problem Statement

Farmers may face difficulties selecting suitable crops based on soil properties and environmental conditions. Incorrect crop selection can affect agricultural productivity.

This project provides a Machine Learning-based crop recommendation system to support data-informed crop selection.

## ✨ Features

- 🌱 ML-based crop recommendation
- 🧪 Soil nutrient input (N, P, K)
- 🌤️ Environmental parameter input
- 📊 Top 3 crop prediction visualization
- 📈 Soil nutrient dashboard
- 🌦️ Environmental condition charts
- 🌾 Crop information and growing season
- 💡 Smart farming guidance
- 🖥️ Interactive web application

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Joblib | Saving and loading the trained model |

## 📂 Project Structure

```text
smart-agriculture-ai/
│
├── data/
│   └── Crop_recommendation.csv
│
├── models/
│   └── crop_model.pkl
│
├── utils/
│
├── app.py
├── train_model.py
├── eda.py
├── inspect_data.py
│
├── requirements.txt
├── README.md
├── .gitignore
└──
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/tanvigaikwad456/smart-agriculture-ai.git
```

### 2. Navigate to the project directory

```bash
cd smart-agriculture-ai
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🧠 Machine Learning Workflow

1. Load the crop recommendation dataset.
2. Explore and analyze the dataset.
3. Prepare input features and target labels.
4. Train the classification model.
5. Evaluate the model using classification metrics.
6. Save the trained model.
7. Load the model into the Streamlit application.
8. Generate crop predictions from user inputs.
9. Display predictions and visualizations.

## 📊 Model Evaluation

The model was evaluated using classification metrics such as:

- Accuracy
- Precision
- Recall
- F1-score

The model achieved approximately **99.55% accuracy** during the initial evaluation on the held-out test data.

This result is dataset-specific and does not guarantee real-world crop suitability or agricultural outcomes.

## 🚀 Future Enhancements

- AI-generated crop recommendation explanations
- Live weather API integration
- Fertilizer recommendation module
- Agricultural market price dashboard
- Farmer registration and login
- Farm record management
- Region-specific crop recommendations
- Live deployment

## ⚠️ Disclaimer

This application provides Machine Learning-based crop suggestions for educational and decision-support purposes.

Actual crop suitability depends on local climate, soil conditions, crop varieties, irrigation, and other agricultural factors. Consult agricultural experts and soil testing services before making farming decisions.

## 👩‍💻 Author

**Tanvi Gaikwad**

Third-Year Computer Science Student

GitHub: [@tanvigaikwad456](https://github.com/tanvigaikwad456)

---

<div align="center">

🌱 Built with Python and Machine Learning

</div>