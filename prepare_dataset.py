"""
Generic script to prepare any Kaggle dataset for the assignment.
This script will clean and prepare your dataset, then save it as an Excel file.
"""

import pandas as pd
import os
import sys

def prepare_dataset(csv_filename, output_filename='Dataset_Data.xlsx'):
    """
    Prepares any CSV dataset for Excel export and Power BI.
    
    Parameters:
    csv_filename: Name of the CSV file to process
    output_filename: Name of the output Excel file
    """
    
    if not os.path.exists(csv_filename):
        print(f"\n❌ Error: File '{csv_filename}' not found!")
        print(f"\nPlease:")
        print(f"1. Download your dataset from Kaggle")
        print(f"2. Place the CSV file in this directory: {os.getcwd()}")
        print(f"3. Run this script again with the correct filename")
        return None
    
    print(f"📊 Loading {csv_filename}...")
    try:
        # Try different encodings if needed
        try:
            df = pd.read_csv(csv_filename)
        except UnicodeDecodeError:
            print("Trying different encoding...")
            df = pd.read_csv(csv_filename, encoding='latin-1')
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return None
    
    print(f"✅ Dataset loaded successfully!")
    print(f"   Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"\n📋 Columns: {list(df.columns)}")
    
    # Display data types
    print(f"\n📊 Data Types:")
    print(df.dtypes)
    
    # Basic data cleaning
    print(f"\n🧹 Cleaning data...")
    
    initial_rows = len(df)
    
    # Remove completely empty rows
    df = df.dropna(how='all')
    print(f"   Removed {initial_rows - len(df)} completely empty rows")
    
    # Remove duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        df = df.drop_duplicates()
        print(f"   Removed {duplicates} duplicate rows")
    
    # Check for missing values
    print(f"\n📊 Missing Values Summary:")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    missing_df = pd.DataFrame({
        'Column': missing.index,
        'Missing Count': missing.values,
        'Percentage': missing_pct.values
    })
    missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
    if len(missing_df) > 0:
        print(missing_df.to_string(index=False))
    else:
        print("   ✅ No missing values found!")
    
    # Identify date columns and convert them
    date_columns = []
    for col in df.columns:
        if df[col].dtype == 'object':
            try:
                # Try to convert to datetime
                pd.to_datetime(df[col].dropna().iloc[0:5])
                date_columns.append(col)
            except:
                pass
    
    if date_columns:
        print(f"\n📅 Converting date columns: {date_columns}")
        for col in date_columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
            df[f'{col}_year'] = df[col].dt.year
            df[f'{col}_month'] = df[col].dt.month
            df[f'{col}_day'] = df[col].dt.day
    
    # Identify numeric columns
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    print(f"\n🔢 Numeric columns: {numeric_cols}")
    
    # Identify categorical columns
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    print(f"📝 Categorical columns: {categorical_cols}")
    
    # Save to Excel with multiple sheets
    print(f"\n💾 Saving to {output_filename}...")
    
    try:
        with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
            # Main data sheet
            df.to_excel(writer, sheet_name='All_Data', index=False)
            
            # Create summary sheets for categorical columns
            summary_created = False
            for cat_col in categorical_cols[:3]:  # Limit to first 3 categorical columns
                if df[cat_col].nunique() < 50:  # Only if reasonable number of categories
                    try:
                        summary = df.groupby(cat_col).agg({
                            col: ['mean', 'count'] for col in numeric_cols[:5]  # First 5 numeric columns
                        }).round(2)
                        sheet_name = f'Summary_by_{cat_col[:25]}'  # Limit sheet name length
                        summary.to_excel(writer, sheet_name=sheet_name)
                        summary_created = True
                    except:
                        pass
            
            # Create basic statistics sheet
            if numeric_cols:
                stats = df[numeric_cols].describe()
                stats.to_excel(writer, sheet_name='Statistics')
        
        print(f"✅ Data saved to {output_filename}")
        print(f"\n📑 Excel file contains:")
        print(f"   - All_Data: Complete dataset")
        if summary_created:
            print(f"   - Summary sheets: Aggregated statistics by category")
        if numeric_cols:
            print(f"   - Statistics: Basic statistical summary")
        
    except Exception as e:
        print(f"❌ Error saving to Excel: {e}")
        print("Make sure you have openpyxl installed: pip install openpyxl")
        return None
    
    # Display basic statistics
    print(f"\n" + "="*60)
    print("DATA SUMMARY")
    print("="*60)
    if numeric_cols:
        print(df[numeric_cols].describe())
    
    print(f"\n✅ Dataset preparation complete!")
    print(f"\n📝 Next steps:")
    print(f"   1. Open Power BI Desktop")
    print(f"   2. Import {output_filename}")
    print(f"   3. Start creating your visualizations!")
    
    return df

if __name__ == "__main__":
    print("="*60)
    print("Dataset Preparation Script")
    print("="*60)
    
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    else:
        # Look for common CSV files in current directory
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv')]
        
        if not csv_files:
            print("\n❌ No CSV files found in current directory!")
            print("\nUsage:")
            print("  python prepare_dataset.py <your_file.csv>")
            print("\nOr place a CSV file in this directory and run:")
            print("  python prepare_dataset.py")
            sys.exit(1)
        
        if len(csv_files) == 1:
            csv_file = csv_files[0]
            print(f"\n📁 Found CSV file: {csv_file}")
        else:
            print(f"\n📁 Found multiple CSV files:")
            for i, f in enumerate(csv_files, 1):
                print(f"   {i}. {f}")
            choice = input("\nEnter the number of the file to process: ")
            try:
                csv_file = csv_files[int(choice) - 1]
            except:
                print("Invalid choice. Using first file.")
                csv_file = csv_files[0]
    
    try:
        df = prepare_dataset(csv_file)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have the required packages installed:")
        print("  pip install pandas openpyxl")




