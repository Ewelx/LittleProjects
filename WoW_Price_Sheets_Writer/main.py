import requests
from bs4 import BeautifulSoup
import gspread
from oauth2client.service_account import ServiceAccountCredentials

SERVER = "turtle-wow/tel-abim"
FACTION = "horde"
ITEMS_SCYTHE = ["mooncloth-14342", "fading-dream-fragment-61197", "arcane-essence-61673", "bright-dream-shard-61199", "nexus-crystal-20725", "black-lotus-13468", "living-essence-12803"]

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "wowpricesheets-e05e409b78f7.json", scope
)

client = gspread.authorize(creds)

sheet = client.open("Urnightmare cons checklist").worksheet("Scythe")

def get_item_price_scraping(server, faction, item_slug):
    base_url = "https://www.wowauctions.net"
    url = f"{base_url}/auctionHouse/{server}/{faction}/{item_slug}"

    print(f"Requête sur l'url : {url}")

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Erreur de chargement :", response.status_code)
        return

    soup = BeautifulSoup(response.text, "html.parser")

    price_element = soup.find('h3', string='Average Buyout').find_next('td')

    if price_element:
        gold = price_element.select_one('td[class*="goldCoin"]')
        silver = price_element.select_one('td[class*="silverCoin"]')
        copper = price_element.select_one('td[class*="copperCoin"]')

        gold_coin = float(gold.text.strip('g')) if gold else 0
        silver_coin = float(silver.text.strip('s'))/100 if silver else 0
        copper_coin = float(copper.text.strip('c'))/10000 if copper else 0

    print("Gold Coin:", gold_coin)
    print("Silver Coin:", silver_coin*100)
    print("Copper Coin:", copper_coin*10000)

    price = gold_coin + silver_coin + copper_coin

    return price

def main():
    prices = {}
    print("Récupération des prix des objets...")
    for item_slug in ITEMS_SCYTHE:
        price = get_item_price_scraping(SERVER, FACTION, item_slug)
        if price is not None:
            prices[item_slug] = price
            print(f"Prix de {item_slug} : {price} pièces d'or")
        else:
            print(f"Erreur lors de la récupération du prix pour {item_slug}")
    
    print("Mise à jour de la feuille de calcul Google Sheets...")
    start_row = 9
    end_row = start_row + len(prices) - 1
    cell_range = f"J{start_row}:J{end_row}"

    values = [[price] for price in prices.values()] 

    sheet.update(values, cell_range)

main()