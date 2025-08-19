# -*- coding: utf-8 -*-
"""
Created on Tue Aug 19 17:45:27 2025

@author: a.arjmand
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

def scrape_digikala(product_name, max_results=10):
    options = webdriver.ChromeOptions()
    # برای دیدن صفحه واقعی، headless را غیرفعال می‌کنیم
    # options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    driver = webdriver.Chrome(options=options)

    url = f"https://www.digikala.com/search/?q={product_name.replace(' ', '%20')}"
    driver.get(url)

    # Scroll به پایین برای لود کامل محصولات
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

    # Explicit wait برای بارگذاری محصولات
    wait = WebDriverWait(driver, 20)
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.product-list_ProductList__item__LiiNI")))

    items = driver.find_elements(By.CSS_SELECTOR, "div.product-list_ProductList__item__LiiNI")[:max_results]

    results = []
    for item in items:
        # استخراج عنوان
        try:
            title = item.find_element(By.TAG_NAME, "h3").text
        except:
            title = "نامشخص"

        # استخراج لینک
        try:
            link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
        except:
            link = "نامشخص"

        # استخراج قیمت واقعی با مسیر دقیق که شما دادید
        try:
            price = item.find_element(By.CSS_SELECTOR,
                "div.pt-1.flex.flex-col.items-stretch.justify-between > div:nth-child(1) > div > span").text
            if not price:
                price = "نامشخص"
        except:
            price = "نامشخص"

        results.append({"title": title, "price": price, "link": link})

    driver.quit()
    return results


if __name__ == "__main__":
    product_name = input("نام محصول را وارد کنید: ")
    data = scrape_digikala(product_name)

    if data:
        df = pd.DataFrame(data)
        df.to_csv("prices.csv", index=False, encoding="utf-8-sig")
        print("✅ نتایج در فایل prices.csv ذخیره شد.")
        print(df)
    else:
        print("هیچ نتیجه‌ای یافت نشد.")

