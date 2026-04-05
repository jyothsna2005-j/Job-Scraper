import requests
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def scrape_jobs():
    url = 'https://realpython.github.io/fake-jobs/'
    logging.info(f"Targeting URL: {url}")
    
    response = requests.get(url)
    if response.status_code != 200:
        logging.error(f"Failed to fetch data, status code: {response.status_code}")
        return []
    
    soup = BeautifulSoup(response.content, 'html.parser')
    job_elements = soup.find_all('div', class_='card-content')
    
    jobs = []
    for job_elem in job_elements:
        title_elem = job_elem.find('h2', class_='title')
        company_elem = job_elem.find('h3', class_='company')
        location_elem = job_elem.find('p', class_='location')
        date_elem = job_elem.find('time')
        
        job_data = {
            'title': title_elem.text.strip() if title_elem else '',
            'company': company_elem.text.strip() if company_elem else '',
            'location': location_elem.text.strip() if location_elem else '',
            'date': date_elem.text.strip() if date_elem else '',
        }
        jobs.append(job_data)
        
    logging.info(f"Scraped {len(jobs)} jobs successfully.")
    return jobs

if __name__ == '__main__':
    data = scrape_jobs()
    print(f"Sample data: {data[:2]}")
