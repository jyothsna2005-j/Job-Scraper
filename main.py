import logging
from scraper import scrape_jobs
from cleaner import clean_data
from visualizer import visualize_data

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline():
    logging.info("--- Starting Job Scraper Pipeline ---")
    
    # 1. Scrape
    logging.info("Phase 1: Scraping...")
    raw_data = scrape_jobs()
    
    # 2. Clean
    logging.info("Phase 2: Cleaning...")
    cleaned_df = clean_data(raw_data)
    
    # 3. Visualize
    logging.info("Phase 3: Visualizing...")
    visualize_data(cleaned_df)
    
    logging.info("--- Job Scraper Pipeline Finished ---")

if __name__ == '__main__':
    run_pipeline()
