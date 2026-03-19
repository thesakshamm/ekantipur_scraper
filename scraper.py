

# ☐ All 5 entertainment articles are extracted with complete data
# ☐ Cartoon of the Day data is complete

#class = "category-description -> h2 -> a"

import pandas as pd
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False) # Set headless=True for running without a visible UI
    page = browser.new_page()
    page.goto("https://ekantipur.com/")
    page.wait_for_load_state("domcontentloaded")

    page.click('a[href="https://ekantipur.com/entertainment"]') #clicks the entertainment link
    page.wait_for_load_state("domcontentloaded")
     
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)") #scrolls to the bottom of the website so that the image of the article is loaded
    page.wait_for_timeout(2000) 

    article_cards = page.locator("div.category-inner-wrapper").all()
    

    title = page.locator("div.category-description h2 a").all()
    article_titles = []
    for t in title[:5]:
        article_titles.append(t.inner_html())
  
    author_name = page.locator("div.author-name p a").all()
    author_names = []
    for a in author_name[:5]:
        if a.inner_html() != 'कान्तिपुर संवाददाता':
            author_names.append(a.inner_html())
        else:
            author_names.append('null')
    
    
    
    image = page.locator("div.category-image a").all()

    image_urls = []  
    for i in image[:5]:
        image_urls.append(i.get_attribute("href"))

    

    data = {"title": article_titles,
            "author": author_names,
            "image_url": image_urls}
    entertainment_df = pd.DataFrame(data)

    page.goto("https://ekantipur.com/")
    page.wait_for_load_state("domcontentloaded")
    page.click('a[href="https://ekantipur.com/cartoon"]')
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(2000) 

    cartoon_image = page.locator("img.loaded").first
    cartoon_url = cartoon_image.get_attribute("src")
    
    cartoon_description= page.locator("div.cartoon-description p").first
    

    text = cartoon_description.inner_html()
    part = text.split(" - ")
    cartoon_title = part[0]
    cartoon_author = part[1]


import json
from itertools import zip_longest

category = "मनोरञ्जन"

entertainment_news = []
for title, image_url, author in zip_longest(article_titles, image_urls, author_names, fillvalue=None):
    entertainment_news.append({
        "title": title,
        "image_url": image_url,
        "category": category,
        "author": author,   # None becomes null in JSON
    })

data = {
    "entertainment_news": entertainment_news,
    "cartoon_of_the_day": {
        "title": cartoon_title,
        "image_url": cartoon_url,
        "author": cartoon_author,
    },
}

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

    

    
    

    


    

    



    

    
    
    
