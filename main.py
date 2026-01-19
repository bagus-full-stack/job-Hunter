import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

KEYWORDS = [
    "Ingénieur IA",
    "Machine Learning Engineer",
    "Data Scientist",
    "Ingénieur Full Stack",
    "Full Stack Developer",
]

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_indeed(keyword):
    url = f"https://fr.indeed.com/jobs?q={keyword.replace(' ', '+')}&l=Ile-de-France&jt=permanent"
    r = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(r.text, "html.parser")
    jobs = soup.select("a.tapItem")

    results = []
    for job in jobs[:10]:
        title = job.select_one("h2 span")
        if title:
            results.append((title.text.strip(), "https://fr.indeed.com" + job["href"]))
    return results


def search_apec(keyword):
    url = f"https://www.apec.fr/candidat/recherche-emploi.html/emploi?motsCles={keyword.replace(' ', '%20')}"
    r = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(r.text, "html.parser")
    jobs = soup.select("a.card-link")

    results = []
    for job in jobs[:10]:
        results.append((job.text.strip(), "https://www.apec.fr" + job["href"]))
    return results


def search_wttj(keyword):
    url = f"https://www.welcometothejungle.com/fr/jobs?query={keyword.replace(' ', '%20')}"
    r = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(r.text, "html.parser")
    jobs = soup.select("a.sc-1ua6y3g-0")

    results = []
    for job in jobs[:10]:
        title = job.text.strip()
        link = "https://www.welcometothejungle.com" + job["href"]
        results.append((title, link))
    return results


def run_monitoring():
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"veille_jobs_{today}.csv"

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Plateforme", "Poste", "Lien"])

        for kw in KEYWORDS:
            for title, link in search_indeed(kw):
                writer.writerow(["Indeed", title, link])

            for title, link in search_apec(kw):
                writer.writerow(["APEC", title, link])

            for title, link in search_wttj(kw):
                writer.writerow(["WTTJ", title, link])

    print(f"Veille terminée : {filename}")


if __name__ == "__main__":
    run_monitoring()
