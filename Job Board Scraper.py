#72th github project --> Job Board Scraper
print('----------Job Board Scraper--------')
import requests
from bs4 import BeautifulSoup


def fetch_page(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page: {e}")
        return None


def parse_jobs(html):
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.find_all("div", class_="card-content")
    
    jobs = []
    for card in cards:
        title = card.find("h2", class_="title").get_text(strip=True)
        company = card.find("h3", class_="company").get_text(strip=True)
        location = card.find("p", class_="location").get_text(strip=True)
        
        jobs.append(f"Title:    {title}\nCompany:  {company}\nLocation: {location}\n")
        
    return jobs


def main():
    print("JOB BOARD SCRAPER")
    
    url = "https://realpython.github.io/fake-jobs/"
    html = fetch_page(url)
    
    if not html:
        return
        
    jobs = parse_jobs(html)
    
    if not jobs:
        print("No jobs found.")
        return
        
    filename = "jobs.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Found {len(jobs)} jobs\n\n")
        f.write("=" * 30 + "\n\n")
        for job in jobs:
            f.write(job + "\n")
            
    print(f"Successfully scraped {len(jobs)} jobs to '{filename}'.")
main()