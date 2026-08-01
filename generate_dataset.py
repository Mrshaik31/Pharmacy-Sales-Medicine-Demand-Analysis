import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Configuration
NUM_ROWS = 1000
OUTPUT_FILE = 'pharmacy_sales.csv'

# Medicine mapping (Medicine -> Category)
MEDICINES = {
    'Paracetamol': 'Fever',
    'Dolo 650': 'Fever',
    'Crocin': 'Fever',
    'Cetirizine': 'Allergy',
    'Benadryl': 'Cold',
    'Vitamin C': 'Vitamins',
    'Azithromycin': 'Fever',
    'Ibuprofen': 'Pain Relief',
    'Metformin': 'Diabetes',
    'Insulin': 'Diabetes',
    'Vicks VapoRub': 'Cold',
    'Allegra': 'Allergy'
}

SEASONS = ['Summer', 'Winter', 'Rainy']

def generate_random_date(start_date, end_date):
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    return start_date + timedelta(days=random_number_of_days)

def get_season_logic_quantity(category, season):
    """Adjust quantity based on the season logic"""
    base_qty = random.randint(1, 50)
    
    if category == 'Fever' and season == 'Rainy':
        return base_qty + random.randint(20, 50)
    elif category == 'Cold' and season == 'Winter':
        return base_qty + random.randint(20, 50)
    elif category == 'Allergy' and season == 'Summer':
        return base_qty + random.randint(20, 50)
    
    return base_qty

def main():
    data = []
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    medicines_list = list(MEDICINES.keys())
    
    for _ in range(NUM_ROWS):
        medicine = random.choice(medicines_list)
        category = MEDICINES[medicine]
        season = random.choice(SEASONS)
        
        # Quantity based on season logic
        quantity_sold = get_season_logic_quantity(category, season)
        
        # Random stock
        stock_left = random.randint(0, 200)
        
        # Random price based on medicine category to be somewhat realistic
        if category == 'Diabetes':
            price = round(random.uniform(50.0, 500.0), 2)
        elif category == 'Vitamins':
            price = round(random.uniform(20.0, 150.0), 2)
        else:
            price = round(random.uniform(10.0, 100.0), 2)
            
        # Sales date and expiry date
        sales_date = generate_random_date(start_date, end_date)
        
        # Expiry date should be after sales date, sometimes near expiry
        expiry_start = sales_date + timedelta(days=10) # At least 10 days after sale
        expiry_end = sales_date + timedelta(days=365*3) # Up to 3 years
        expiry_date = generate_random_date(expiry_start, expiry_end)
        
        data.append({
            'Medicine_Name': medicine,
            'Category': category,
            'Quantity_Sold': quantity_sold,
            'Stock_Left': stock_left,
            'Price': price,
            'Sales_Date': sales_date.strftime('%Y-%m-%d'),
            'Expiry_Date': expiry_date.strftime('%Y-%m-%d'),
            'Season': season
        })
        
    df = pd.DataFrame(data)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Successfully generated {NUM_ROWS} rows in {OUTPUT_FILE}")

if __name__ == '__main__':
    main()
