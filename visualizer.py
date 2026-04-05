import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def visualize_data(df):
    if df.empty:
        logging.warning("DataFrame is empty, nothing to visualize.")
        return
        
    # Set styling
    sns.set_theme(style="whitegrid")
    
    # Visualization 1: Top Job Locations
    plt.figure(figsize=(10, 6))
    top_locations = df['location'].value_counts().head(10)
    sns.barplot(x=top_locations.values, y=top_locations.index, hue=top_locations.index, palette="viridis", legend=False)
    plt.title('Top 10 Job Locations')
    plt.xlabel('Number of Jobs')
    plt.ylabel('Location')
    plt.tight_layout()
    plt.savefig('top_locations.png')
    logging.info("Saved visualization: top_locations.png")
    
    # Visualization 2: Top Companies
    plt.figure(figsize=(10, 6))
    top_companies = df['company'].value_counts().head(10)
    sns.barplot(x=top_companies.values, y=top_companies.index, hue=top_companies.index, palette="mako", legend=False)
    plt.title('Top 10 Hiring Companies')
    plt.xlabel('Number of Jobs')
    plt.ylabel('Company')
    plt.tight_layout()
    plt.savefig('top_companies.png')
    logging.info("Saved visualization: top_companies.png")

if __name__ == '__main__':
    # For standalone testing if a CSV exists
    try:
        df = pd.read_csv('cleaned_jobs.csv')
        visualize_data(df)
    except FileNotFoundError:
        logging.error("cleaned_jobs.csv not found. Run main pipeline first.")
