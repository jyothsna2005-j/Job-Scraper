import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def clean_data(raw_jobs):
    if not raw_jobs:
        logging.warning("No data to clean.")
        return pd.DataFrame()
        
    df = pd.DataFrame(raw_jobs)
    initial_len = len(df)
    
    # Drop duplicates
    df = df.drop_duplicates()
    logging.info(f"Dropped {initial_len - len(df)} duplicate records.")
    
    # Handle missing values
    df = df.dropna(subset=['title', 'company'])
    
    # Clean whitespace strings just in case
    df['title'] = df['title'].str.strip()
    df['company'] = df['company'].str.strip()
    
    # Clean location (often has newline characters or extra spaces)
    df['location'] = df['location'].str.strip()
    df['location'] = df['location'].str.replace('\n', '', regex=False)
    
    # Save to CSV
    output_file = 'cleaned_jobs.csv'
    df.to_csv(output_file, index=False)
    logging.info(f"Cleaned data saved to {output_file}. Row count: {len(df)}")
    
    return df
