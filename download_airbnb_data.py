"""
Script to download and prepare Airbnb NYC dataset for the assignment.
This script will download the dataset from Kaggle and save it as an Excel file.
"""

import pandas as pd
import os

# Note: You'll need to install kaggle package: pip install kaggle
# And set up Kaggle API credentials: https://www.kaggle.com/docs/api

def download_and_prepare_data():
    """
    Downloads Airbnb NYC dataset and prepares it for Excel export.
    """
    print("Downloading Airbnb NYC dataset...")
    
    # If you have kaggle API set up, uncomment this:
    # from kaggle.api.kaggle_api_extended import KaggleApi
    # api = KaggleApi()
    # api.authenticate()
    # api.dataset_download_files('dgomonov/new-york-city-airbnb-open-data', unzip=True)
    
    # For manual download: Go to https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data
    # Download the AB_NYC_2019.csv file
    
    # Load the CSV file (assuming it's in the same directory)
    csv_file = 'AB_NYC_2019.csv'
    
    if not os.path.exists(csv_file):
        print(f"\n⚠️  File '{csv_file}' not found!")
        print("\nPlease download the dataset manually:")
        print("1. Visit: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data")
        print("2. Click 'Download' and extract the CSV file")
        print("3. Place 'AB_NYC_2019.csv' in this directory")
        print("4. Run this script again")
        return
    
    print(f"Loading {csv_file}...")
    df = pd.read_csv(csv_file)
    
    print(f"\nDataset loaded successfully!")
    print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"\nColumns: {list(df.columns)}")
    
    # Basic data cleaning
    print("\nCleaning data...")
    
    # Remove duplicates
    initial_rows = len(df)
    df = df.drop_duplicates()
    print(f"Removed {initial_rows - len(df)} duplicate rows")
    
    # Handle missing values in key columns
    if 'price' in df.columns:
        df = df[df['price'] > 0]  # Remove listings with price = 0
        print(f"Removed listings with price = 0")
    
    # Create additional useful columns for visualization
    if 'last_review' in df.columns:
        df['last_review'] = pd.to_datetime(df['last_review'], errors='coerce')
        df['review_year'] = df['last_review'].dt.year
        df['review_month'] = df['last_review'].dt.month
    
    # Save to Excel
    excel_file = 'Airbnb_NYC_Data.xlsx'
    print(f"\nSaving to {excel_file}...")
    
    with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='All_Data', index=False)
        
        # Create summary sheets for easier analysis
        if 'neighbourhood_group' in df.columns:
            summary = df.groupby('neighbourhood_group').agg({
                'price': ['mean', 'median', 'count'],
                'number_of_reviews': 'mean',
                'availability_365': 'mean'
            }).round(2)
            summary.to_excel(writer, sheet_name='Summary_by_Borough')
        
        if 'room_type' in df.columns:
            room_summary = df.groupby('room_type').agg({
                'price': ['mean', 'median', 'count'],
                'number_of_reviews': 'mean'
            }).round(2)
            room_summary.to_excel(writer, sheet_name='Summary_by_RoomType')
    
    print(f"✅ Data saved to {excel_file}")
    print(f"\nExcel file contains:")
    print("  - All_Data: Complete dataset")
    print("  - Summary_by_Borough: Aggregated statistics by neighborhood group")
    print("  - Summary_by_RoomType: Aggregated statistics by room type")
    
    # Display basic statistics
    print("\n" + "="*50)
    print("DATA SUMMARY")
    print("="*50)
    print(df.describe())
    
    return df

if __name__ == "__main__":
    try:
        df = download_and_prepare_data()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have the required packages installed:")
        print("  pip install pandas openpyxl")




