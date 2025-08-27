import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.detik.com/search/searchall"

def scrape_detik(query, pages=3):
    results = []
    headers = {"User-Agent": "Mozilla/5.0"}

    for page in range(1, pages + 1):
        params = {"query": query, "page": page}
        try:
            response = requests.get(BASE_URL, params=params, timeout=10, headers=headers)
            if response.status_code != 200:
                continue

            soup = BeautifulSoup(response.text, "html.parser")
            articles = soup.select(".list-content__item")

            for art in articles:
                # Link & Judul
                link_tag = art.select_one(".media__link")
                link = link_tag["href"] if link_tag else ""
                title_tag = art.select_one(".media__title")
                if title_tag:
                    title = title_tag.get_text(strip=True)
                elif link_tag and link_tag.has_attr("title"):
                    title = link_tag["title"].strip()
                else:
                    title = "No Title"

                # Waktu publikasi
                time_tag = art.select_one(".media__date")
                pub_time = time_tag.get_text(strip=True) if time_tag else "Unknown"

                # Gambar
                img_tag = art.select_one("img")
                image = img_tag["src"] if img_tag else None

                # Body
                body_text = ""
                if link:
                    try:
                        detail_res = requests.get(link, timeout=10, headers=headers)
                        if detail_res.status_code == 200:
                            detail_soup = BeautifulSoup(detail_res.text, "html.parser")
                            body_paras = detail_soup.select("article p")
                            body_text = " ".join([p.get_text(strip=True) for p in body_paras])
                    except:
                        body_text = ""

                results.append({
                    "title": title,
                    "link": link,
                    "image": image,
                    "time": pub_time,
                    "body": body_text
                })
        except Exception as e:
            print("Error:", e)

    return results
