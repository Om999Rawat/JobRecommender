import os
import requests
from dotenv import load_dotenv

load_dotenv()

def fetch_jooble_jobs(search_query, location="", rows=10):
    api_key = os.getenv("JOOBLE_API_KEY")
    url = f"https://jooble.org/api/{api_key}"

    body = {
        "keywords": search_query,
        "location": location
    }

    try:
        response = requests.post(url, json=body)
        response.raise_for_status()
        data = response.json()

        jobs = []
        for job in data.get("jobs", [])[:rows]:
            jobs.append({
                "title": job.get("title"),
                "company": job.get("company"),
                "location": job.get("location"),
                "url": job.get("link")
            })
        return jobs
    except Exception as e:
        print("Error fetching Jooble jobs:", e)
        return []


def fetch_remotive_jobs(search_query, category=None, rows=50):
    url = "https://remotive.com/api/remote-jobs"
    params = {"search": search_query}
    if category:
        params["category"] = category

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        jobs_data = response.json().get("jobs", [])

        jobs = []
        for job in jobs_data[:rows]:
            jobs.append({
                "title": job.get("title"),
                "company": job.get("company_name"),
                "location": job.get("candidate_required_location"),
                "url": job.get("url")
            })
        return jobs
    except Exception as e:
        print("Error fetching Remotive jobs:", e)
        return []


def fetch_all_jobs(search_query, location=None, rows=50):
    return {
        "Remotive": fetch_remotive_jobs(search_query, rows=rows),
        "Jooble": fetch_jooble_jobs(search_query, location=location or "", rows=rows)
    }
