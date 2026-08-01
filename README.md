# 🏥 Pharmacy Sales & Medicine Demand Analysis

A simple, beginner-friendly Data Science web application designed to help pharmacies analyze medicine sales, detect seasonal demand trends, compare stock vs. expiry, and predict future medicine demand.

## Features

- **Dashboard**: View key metrics such as Total Sales, Total Revenue, Top Selling Medicine, Low Stock Medicines, and Near Expiry Medicines.
- **Sales Analysis**: Visualize monthly sales, revenue trends, and top medicines using Chart.js.
- **Seasonal Demand Analysis**: Understand which medicines sell more in specific seasons (e.g., cold medicines in Winter, allergy medicines in Summer).
- **Expiry Analysis**: Monitor medicines that are nearing expiration or have high stock but low sales.
- **Machine Learning Prediction**: Predict future medicine demand using a trained Random Forest Regressor based on Category and Season.

## Technologies Used

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla), Chart.js
- **Backend**: Python, Flask
- **Data Science**: Pandas, NumPy, Scikit-learn, Matplotlib
- **Database**: CSV File (`pharmacy_sales.csv`)
- **Machine Learning**: Random Forest Regressor

## Project Structure

```text
project/
│
├── app.py                     # Main Flask application
├── requirements.txt           # Python dependencies
├── pharmacy_sales.csv         # Generated dataset
├── generate_dataset.py        # Script to create the dataset
├── train_model.py             # Script to train and save the ML model
├── model/
│   ├── demand_model.pkl       # Saved Random Forest model
│   ├── le_category.pkl        # Category label encoder
│   └── le_season.pkl          # Season label encoder
├── templates/
│   └── index.html             # Dashboard UI
├── static/
│   ├── style.css              # Custom styles
│   └── script.js              # Frontend logic and charts
├── notebooks/
│   └── analysis.ipynb         # EDA notebook (placeholder)
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone or Download the Project**
   Make sure you have Python installed on your system.

2. **Install Dependencies**
   Open a terminal in the project directory and run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate Dataset**
   Run the dataset generation script to create `pharmacy_sales.csv`:
   ```bash
   python generate_dataset.py
   ```

4. **Train the Machine Learning Model**
   Train the Random Forest model and save it to the `model/` folder:
   ```bash
   python train_model.py
   ```

5. **Run the Application**
   Start the Flask web server:
   ```bash
   python app.py
   ```

6. **Access the Dashboard**
   Open your web browser and go to:
   http://127.0.0.1:5000

## Notes
- This application uses a generated mock dataset for demonstration purposes.
- It is designed to be simple, without a complex database or authentication system, making it perfect for learning or college project submissions.
# Pharmacy-Sales-Medicine-Demand-Analysis
