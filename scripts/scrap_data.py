import requests
from bs4 import BeautifulSoup

import psycopg2

import re

from dotenv import load_dotenv
import os

from utils.parsing_tools import parse_year, parse_condition_body, parse_engine_capacity, parse_fuel_type, parse_gearbox, parse_mileage


load_dotenv()

conn = psycopg2.connect(dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"))

cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS parced_data;")
cur.execute("CREATE TABLE parced_data (id SERIAL PRIMARY KEY, price INT, year INT, body VARCHAR(15), condition VARCHAR(10), engine_capacity FLOAT, fuel_type VARCHAR(15), gearbox VARCHAR(15), mileage INT)")


url = "https://kolesa.kz/cars/chevrolet/cobalt/"
dop = "?page="
page_num = 1

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/127.0.0.1 Safari/537.36"
}

response = requests.get(url, headers=headers)
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "lxml")
while True:

    prices = soup.find_all("span", {"class":"a-card__price"})
    descriptions = soup.find_all("p", {"class":"a-card__description"})

    for p, d in zip(prices, descriptions):
        price_text = p.get_text(strip=True)
        price = re.sub(r"\D", "", price_text)

        description_text = d.get_text(strip=True)

        year = parse_year(description_text)
        condition, body = parse_condition_body(description_text)
        engine_capacity = parse_engine_capacity(description_text)
        fuel_type = parse_fuel_type(description_text)
        gearbox = parse_gearbox(description_text)
        mileage = parse_mileage(description_text)

        print("year " + year)
        print("body " + body)
        print("condition " + condition)
        print("engine capacity " + str(engine_capacity))
        print("fuel type " + str(fuel_type))
        print("gearbox " + gearbox)
        print("mileage " + str(mileage))


        cur.execute("INSERT INTO parced_data (price, year, body, condition, engine_capacity, fuel_type, gearbox, mileage) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", (price, year, body, condition, engine_capacity, fuel_type, gearbox, mileage))


    if soup.find("span", {"class":"gray right-arrow"}):
        break
    
    page_num += 1
    if page_num == 2:
        url += dop

    response = requests.get(url+str(page_num), headers=headers)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "lxml")
    
conn.commit()
cur.close()
conn.close()