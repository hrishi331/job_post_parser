from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    l = []
    n = 1
    for p in range(1,102):
        url = f"https://www.naukri.com/data-scientist-jobs-{p}?functionAreaIdGid=3&glbl_qcrc=1019&ugTypeGid=9502&experience=5"

        page.goto(url,timeout=60000)
        page.wait_for_selector("div.srp-jobtuple-wrapper")
        data_cards = page.query_selector_all("div.srp-jobtuple-wrapper")
        for data_card in data_cards:
            try :
                job = data_card.query_selector("h2 a")
                job_title = job.get_attribute("title")
                job_link = job.get_attribute("href")

                d = {}
                print(job_link)
                print(job_title)
                d['Job'] = job_title
                d['Link'] = job_link
                l.append(d)
                print(f"{n} | page {p} done!")
            except:
                print(f"{n} | page {p} not done!")
            n = n+1



        
        
    with open("1_Title_link.json","w") as file:
        json.dump(l,file)
        
