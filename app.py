from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import pickle
import os
from datetime import datetime

app = Flask(__name__)

# Load dataset for analytics
DATA_FILE = 'pharmacy_sales.csv'

# Load model and encoders
MODEL_PATH = 'model/demand_model.pkl'
LE_CATEGORY_PATH = 'model/le_category.pkl'
LE_SEASON_PATH = 'model/le_season.pkl'

def get_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()

def load_ml_assets():
    model, le_category, le_season = None, None, None
    if os.path.exists(MODEL_PATH) and os.path.exists(LE_CATEGORY_PATH) and os.path.exists(LE_SEASON_PATH):
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        with open(LE_CATEGORY_PATH, 'rb') as f:
            le_category = pickle.load(f)
        with open(LE_SEASON_PATH, 'rb') as f:
            le_season = pickle.load(f)
    return model, le_category, le_season

@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/analysis')
def analysis_data():
    df = get_data()
    if df.empty:
        return jsonify({"error": "Dataset not found"}), 404
        
    df['Revenue'] = df['Quantity_Sold'] * df['Price']
    
    # 1. KPIs
    total_sales = int(df['Quantity_Sold'].sum())
    total_revenue = float(df['Revenue'].sum())
    
    # Top selling medicine
    top_medicine = df.groupby('Medicine_Name')['Quantity_Sold'].sum().idxmax()
    
    # Low Stock (Stock < 20)
    low_stock_count = len(df[df['Stock_Left'] < 20]['Medicine_Name'].unique())
    
    # Near Expiry (Expiry within 30 days)
    # Convert dates to datetime objects for accurate comparison
    df['Expiry_Date'] = pd.to_datetime(df['Expiry_Date'])
    today = pd.to_datetime('2024-05-01') # Mock 'today' to be within our dataset range
    # Find expiry dates that are within 30 days from 'today' and strictly after 'today'
    near_expiry = df[(df['Expiry_Date'] > today) & (df['Expiry_Date'] <= today + pd.Timedelta(days=30))]
    near_expiry_count = len(near_expiry['Medicine_Name'].unique())
    
    # 2. Charts Data
    # Monthly sales (Mocking months using indices for simplicity, or we can use Sales_Date)
    df['Sales_Date'] = pd.to_datetime(df['Sales_Date'])
    df['Month'] = df['Sales_Date'].dt.strftime('%b %Y')
    
    # Group by month and sort by date correctly
    monthly_sales_df = df.groupby(df['Sales_Date'].dt.to_period('M')).agg({'Quantity_Sold':'sum', 'Revenue':'sum'}).reset_index()
    monthly_sales_df['Month'] = monthly_sales_df['Sales_Date'].dt.strftime('%b %Y')
    monthly_sales_df = monthly_sales_df.tail(6) # Get last 6 months
    
    months = monthly_sales_df['Month'].tolist()
    sales_data = monthly_sales_df['Quantity_Sold'].tolist()
    revenue_data = monthly_sales_df['Revenue'].tolist()
    
    # Top 5 medicines
    top_5_meds = df.groupby('Medicine_Name')['Quantity_Sold'].sum().nlargest(5)
    top_med_names = top_5_meds.index.tolist()
    top_med_sales = top_5_meds.values.tolist()
    
    # Seasonal Demand
    seasonal_demand = df.groupby('Season')['Quantity_Sold'].sum()
    seasons = seasonal_demand.index.tolist()
    seasonal_sales = seasonal_demand.values.tolist()

    return jsonify({
        "kpis": {
            "total_sales": total_sales,
            "total_revenue": total_revenue,
            "top_medicine": top_medicine,
            "low_stock_count": low_stock_count,
            "near_expiry_count": near_expiry_count
        },
        "charts": {
            "months": months,
            "monthly_sales": sales_data,
            "monthly_revenue": revenue_data,
            "top_medicines": {
                "names": top_med_names,
                "sales": top_med_sales
            },
            "seasonal_demand": {
                "seasons": seasons,
                "sales": seasonal_sales
            }
        }
    })

@app.route('/predict', methods=['POST'])
def predict_demand():
    model, le_category, le_season = load_ml_assets()
    if not model or not le_category or not le_season:
        return jsonify({"error": "Model not trained yet."}), 500
        
    try:
        data = request.json
        category = data.get('category')
        season = data.get('season')
        
        # Transform inputs using the saved LabelEncoders
        # Handle unseen labels gracefully (though for this app they should be known)
        try:
            cat_encoded = le_category.transform([category])[0]
            season_encoded = le_season.transform([season])[0]
        except ValueError as ve:
             return jsonify({"error": f"Invalid category or season. {ve}"}), 400
        
        # Predict
        features = np.array([[cat_encoded, season_encoded]])
        prediction = model.predict(features)[0]
        
        return jsonify({
            "predicted_demand": int(prediction),
            "category": category,
            "season": season
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
