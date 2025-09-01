import json 
import time

with open("1_Title_link.json","r") as file:
    job_ = json.load(file)
posts = [i['Job'] for i in job_]
cleaned_job_titles = []
for i in (set(posts)):
    i = i.lower()
    x = "data" in i 
    y = "scien" in i
    if x & y:
        cleaned_job_titles.append(i)
    else:
        pass
print("Job Titles cleaned!")



specific_ds_jobs = []
for i in cleaned_job_titles:
    for j in job_:
        if j['Job'].lower() == i:
            specific_ds_jobs.append(j)
        else:
            pass
print("Specifically ds jobs selected")




from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()


    for n,i in enumerate(specific_ds_jobs):
        try:
            url = i['Link']
            page.goto(url)
            page.goto(url,timeout=60000)
            page.wait_for_selector("div.styles_JDC__dang-inner-html__h0K4t")
            
            para = page.query_selector("div.styles_JDC__dang-inner-html__h0K4t")
            description = para.inner_text()
            line_list = description.splitlines()
            with open(f"2_job_descriptions/{n}.txt","w") as file:
                for l in line_list:
                    file.write(l+"\n")
        except:
            print(f"Job description {n} not done!")
            time.sleep(3)
            continue



