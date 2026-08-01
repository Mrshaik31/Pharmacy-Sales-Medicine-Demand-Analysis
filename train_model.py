import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import pickle
import os

def main():
    print("Loading dataset...")
    try:
        df = pd.DataFrame()
        # Ensure the file exists
        if os.path.exists('pharmacy_sales.csv'):
            df = pd.read_csv('pharmacy_sales.csv')
        else:
            print("Error: pharmacy_sales.csv not found. Run generate_dataset.py first.")
            return
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return

    print("Preprocessing data...")
    # Initialize LabelEncoders
    le_category = LabelEncoder()
    le_season = LabelEncoder()
    
    # Fit and transform
    df['Category_Encoded'] = le_category.fit_transform(df['Category'])
    df['Season_Encoded'] = le_season.fit_transform(df['Season'])
    
    # Features (X) and Target (y)
    # Target: Quantity_Sold
    # Features: Category, Season
    # Note: We include some random noise or previous sales if available, but keeping it simple as requested.
    # To predict future demand based on category and season.
    
    X = df[['Category_Encoded', 'Season_Encoded']]
    y = df['Quantity_Sold']
    
    print("Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest Regressor model...")
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate accuracy (R^2 Score)
    accuracy = model.score(X_test, y_test)
    print(f"Model Training Completed. Accuracy (R^2 Score): {accuracy:.2f}")
    
    # Sample Prediction
    print("\nSample Predictions:")
    sample_X = X_test.head()
    sample_y = y_test.head()
    predictions = model.predict(sample_X)
    
    for i, (pred, actual) in enumerate(zip(predictions, sample_y)):
        print(f"Predicted Demand: {int(pred)} | Actual Sales: {actual}")
    
    # Create model directory if it doesn't exist
    if not os.path.exists('model'):
        os.makedirs('model')
        
    print("\nSaving model and encoders...")
    # Save the model
    with open('model/demand_model.pkl', 'wb') as f:
        pickle.dump(model, f)
        
    # Also save the label encoders so we can use them during inference
    with open('model/le_category.pkl', 'wb') as f:
        pickle.dump(le_category, f)
        
    with open('model/le_season.pkl', 'wb') as f:
        pickle.dump(le_season, f)
        
    print("Model saved to model/demand_model.pkl successfully!")

if __name__ == '__main__':
    main()
