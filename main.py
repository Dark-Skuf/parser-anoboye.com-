from playwright.sync_api import sync_playwright
from fake_useragent import UserAgent



url = "https://anoboye.com/the-eminence-in-shadow-season-1-dub"


with sync_playwright() as p:
    # browser initialization
    browser = p.chromium.launch()
    page = browser.new_page()

    page.goto(url)

    # get episod titles and urls
    root = page.query_selector('.eplister')
    items = root.query_selector_all('li')

    episodes = {}
    for li in items:
        a = li.query_selector('a')

        title = li.query_selector('.epl-title').text_content()
        href = a.get_attribute('href')
        
        episodes[title] = href
    
    browser.close()