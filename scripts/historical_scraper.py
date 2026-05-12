import argparse
import os
import re
from datetime import datetime, timezone
import dateutil.parser
import requests
from bs4 import BeautifulSoup
import time
import random

def parse_args():
    parser = argparse.ArgumentParser(description="Invicti Historical Blog Scraper")
    parser.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", help="End date (YYYY-MM-DD)")
    parser.add_argument("--start-page", type=int, default=1, help="Start page number")
    parser.add_argument("--end-page", type=int, help="End page number")
    return parser.parse_args()

def extract_date_from_soup(soup):
    date_text = soup.find(string=re.compile(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\s+\d{1,2},\s+\d{4}'))
    if date_text:
        try:
            # Strip non-breaking spaces and other weird characters
            clean_date = re.sub(r'[^A-Za-z0-9\s,]', '', date_text).strip()
            return dateutil.parser.parse(clean_date).replace(tzinfo=timezone.utc)
        except Exception as e:
            print(f"Failed to parse date string '{date_text}': {e}")
    return None

def scrape_article(url):
    print(f"Scraping content from {url}...")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Extract Title
    title = ""
    h1 = soup.find('h1')
    if h1:
        title = h1.get_text(strip=True)
    elif soup.title:
        title = soup.title.string.split('|')[0].strip()
        
    # Extract Date
    pub_date = extract_date_from_soup(soup)
    if not pub_date:
        pub_date = datetime.now(timezone.utc) # Fallback to today if not found
        print("Warning: Could not extract date, defaulting to today.")

    # Extract Content
    content_divs = soup.find_all('div', class_='w-richtext')
    if not content_divs:
        article = soup.find('article')
        if article:
            content_divs = [article]
        else:
            for tag in soup(['nav', 'footer', 'header', 'script', 'style']):
                tag.decompose()
            content = soup.body.get_text(separator='\n', strip=True) if soup.body else ""
            return {'title': title, 'date': pub_date, 'content': content, 'link': url}

    text_parts = []
    for div in content_divs:
        text_parts.append(div.get_text(separator='\n', strip=True))
        
    content = '\n'.join(text_parts)
    return {'title': title, 'date': pub_date, 'content': content, 'link': url}

def get_page_links(page_num):
    print(f"\n--- Fetching Page {page_num} ---")
    url = f"https://www.invicti.com/blog/web-security/?70cac4f9_page={page_num}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    res = requests.get(url, headers=headers)
    res.raise_for_status()
    
    soup = BeautifulSoup(res.text, 'html.parser')
    feed_divs = soup.find_all('div', role='listitem')
    
    links = []
    for div in feed_divs:
        a = div.find('a', href=True)
        if a and '/blog/web-security/' in a['href']:
            href = a['href']
            if not href.startswith('http'):
                href = f"https://www.invicti.com{href}"
            links.append(href)
            
    return list(set(links))

def check_if_exists(url, dirs_to_check):
    # This checks if an existing file contains the URL to prevent duplicate scraping
    for directory in dirs_to_check:
        if not os.path.exists(directory):
            continue
        for filename in os.listdir(directory):
            if filename.endswith(".txt"):
                filepath = os.path.join(directory, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    head = f.read(1000)
                    if url in head:
                        return True
    return False

def process_item(item, prompt_template_path, output_dir, reports_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
        
    with open(prompt_template_path, 'r', encoding='utf-8') as f:
        prompt_template = f.read()
        
    placeholder = "[PASTE VULNERABILITY REPORT OR TEMPLATE HERE]"
    populated_prompt = prompt_template.replace(placeholder, f"Title: {item['title']}\nLink: {item['link']}\n\nContent:\n{item['content']}")
    
    safe_title = re.sub(r'[^a-zA-Z0-9_\-]', '_', item['title'].lower())
    filename = f"{item['date'].strftime('%Y-%m-%d')}_{safe_title[:50]}.txt"
    
    # Save prompt
    filepath = os.path.join(output_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(populated_prompt)
    print(f"Saved populated prompt to {filepath}")
    
    # Save raw
    report_filepath = os.path.join(reports_dir, filename)
    with open(report_filepath, 'w', encoding='utf-8') as f:
        f.write(f"Title: {item['title']}\nLink: {item['link']}\n\n{item['content']}")

def is_date_in_range(item_date, start_date_str, end_date_str):
    if not start_date_str and not end_date_str:
        return True
        
    start_date = None
    end_date = None
    if start_date_str:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    if end_date_str:
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)

    if start_date and item_date < start_date:
        return False
    if end_date and item_date > (end_date + dateutil.relativedelta.relativedelta(days=1)):
        return False
    return True

def main():
    args = parse_args()
    
    if not args.end_page and not args.start_date and not args.end_date:
        print("Please provide --start-page and --end-page OR date boundaries.")
        return

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prompt_template_path = os.path.join(BASE_DIR, "prompt")
    output_dir = os.path.join(BASE_DIR, "historical_prompts_to_run")
    reports_dir = os.path.join(BASE_DIR, "historical_reports")
    original_reports_dir = os.path.join(BASE_DIR, "reports")
    
    page_num = args.start_page
    end_page = args.end_page if args.end_page else 1000 # Safety limit
    
    while page_num <= end_page:
        links = get_page_links(page_num)
        if not links:
            print(f"No more links found on page {page_num}. Exiting.")
            break
            
        for link in links:
            if check_if_exists(link, [reports_dir, original_reports_dir]):
                print(f"Skipping {link} (Already processed)")
                continue
                
            # Random delay to prevent rate-limiting
            time.sleep(random.uniform(0.5, 1.5))
            
            try:
                item = scrape_article(link)
                
                # If doing date filtering, check if valid
                if args.start_date or args.end_date:
                    if not is_date_in_range(item['date'], args.start_date, args.end_date):
                        print(f"Article date {item['date']} is out of bounds. Skipping.")
                        # If the date is older than our start_date, we might want to break entirely.
                        # But blogs can sometimes be out of order, so we just skip.
                        if args.start_date:
                            start_date = datetime.strptime(args.start_date, "%Y-%m-%d").replace(tzinfo=timezone.utc)
                            if item['date'] < start_date:
                                print("Found article older than start_date. Assuming we have passed the range.")
                                return
                        continue
                        
                process_item(item, prompt_template_path, output_dir, reports_dir)
            except Exception as e:
                print(f"Failed to process {link}: {e}")
                
        page_num += 1

if __name__ == "__main__":
    main()
