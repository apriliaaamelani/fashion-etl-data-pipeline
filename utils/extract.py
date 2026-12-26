import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def extract_products(pages=50):
    all_products = []
    base_url = "https://fashion-studio.dicoding.dev"

    for page in range(1, pages + 1):
        print(f"[INFO] Scraping halaman {page}...")
        url = base_url if page == 1 else f"{base_url}/page{page}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            product_cards = soup.find_all("div", class_="product-details")

            if not product_cards:
                print(f"[INFO] Tidak ada produk ditemukan di halaman {page}")
                continue

            for card in product_cards:
                try:
                    title_tag = card.find("h3", class_="product-title")
                    price_tag = card.find("span", class_="price")
                    p_tags = card.find_all("p")

                    # Validasi elemen wajib
                    if not title_tag or not price_tag or len(p_tags) < 4:
                        continue

                    title = title_tag.text.strip()
                    if title == "Unknown Product":
                        continue

                    # Parsing & pembersihan nilai
                    price_text = price_tag.text.strip().replace("$", "")
                    price = float(price_text)

                    rating_text = p_tags[0].text.strip().replace("Rating: ⭐", "").replace("/ 5", "").strip()
                    if "Invalid" in rating_text:
                        continue
                    rating = float(rating_text)

                    colors_text = p_tags[1].text.strip().replace("Colors", "").strip()
                    colors = int(colors_text)

                    size = p_tags[2].text.replace("Size: ", "").strip()
                    gender = p_tags[3].text.replace("Gender: ", "").strip()

                    timestamp = datetime.now().isoformat()

                    all_products.append({
                        "title": title,
                        "price": price,
                        "rating": rating,
                        "colors": colors,
                        "size": size,
                        "gender": gender,
                        "timestamp": timestamp
                    })
                except Exception as e:
                    print(f"[!] Gagal memproses produk di halaman {page}: {e}")

        except requests.exceptions.RequestException as e:
            print(f"[ERROR] Gagal mengambil data dari halaman {page}: {e}")
            continue

    return pd.DataFrame(all_products)

