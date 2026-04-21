import requests
import pandas as pd

def scrape_seek(job_title, pages=5):
    jobs = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json, text/plain, */*',
        'Referer': 'https://www.seek.com.au/',
    }
    
    for page in range(1, pages + 1):
        url = f"https://www.seek.com.au/api/chalice-search/v4/search?siteKey=AU-Main&where=Australia&keywords={job_title}&page={page}&pageSize=20"
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            listings = data.get('data', [])
            for job in listings:
                jobs.append({
                    'title': job.get('title', ''),
                    'company': job.get('advertiser', {}).get('description', ''),
                    'location': job.get('location', ''),
                    'area': job.get('area', ''),
                    'search_term': job_title
                })
            print(f"Page {page} for '{job_title}': {len(listings)} jobs")
        else:
            print(f"Failed page {page} for '{job_title}': status {response.status_code}")
    
    return jobs

all_jobs = []
for role in ['data analyst', 'financial analyst', 'business analyst']:
    all_jobs.extend(scrape_seek(role, pages=5))

df = pd.DataFrame(all_jobs)
df.to_csv('jobs_raw.csv', index=False)
print(f"\nTotal jobs scraped: {len(df)}")
print(df.head())