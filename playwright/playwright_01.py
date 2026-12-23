# অটো ওয়েবসাইটের SEO ইনফরমেশন বের করা

import json
from playwright.sync_api import sync_playwright

def get_attr(page, selector, attr="content"):
    loc = page.locator(selector)
    return loc.first.get_attribute(attr) if loc.count() > 0 else None

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto("https://w3schools.com")

    title = page.title()
    description = get_attr(page, "meta[name='Description'], meta[name='description']")
    keywords = get_attr(page, "meta[name='Keywords'], meta[name='keywords']")
    og_site_name = get_attr(page, "meta[property='og:site_name']")
    og_url = get_attr(page, "meta[property='og:url']")
    og_title = get_attr(page, "meta[property='og:title']")
    og_description = get_attr(page, "meta[property='og:description']")
    og_image = get_attr(page, "meta[property='og:image']")
    manifest = get_attr(page, "link[rel='manifest']", attr="href")

    seo_info = {
        "title": title,
        "description": description,
        "keywords": keywords,
        "og_site_name": og_site_name,
        "og_url": og_url,
        "og_title": og_title,
        "og_description": og_description,
        "og_image": og_image,
        "manifest": manifest
    }
    print(seo_info)

    with open("seo_info.json", "w", encoding="utf-8") as f:
        json.dump(seo_info, f, ensure_ascii=False, indent=4)

    print("JSON Saved")


    browser.close()
