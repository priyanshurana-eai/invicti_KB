import argparse
import os
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
import dateutil.parser
import requests
from bs4 import BeautifulSoup

def parse_args():
    parser = argparse.ArgumentParser(description="Invicti Blog Scraper")
    parser.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", help="End date (YYYY-MM-DD)")
    parser.add_argument("--all-time", action="store_true", help="Download all time blogs")
    return parser.parse_args()

def fetch_rss_items(rss_url):
    print(f"Fetching RSS feed from {rss_url}...")
    response = requests.get(rss_url)
    response.raise_for_status()
    root = ET.fromstring(response.content)
    
    items = []
    for item in root.findall('./channel/item'):
        title = item.find('title').text
        link = item.find('link').text
        pub_date_str = item.find('pubDate').text
        # Parse the pubDate
        pub_date = dateutil.parser.parse(pub_date_str)
        items.append({
            'title': title,
            'link': link,
            'date': pub_date
        })
    return items

def filter_items_by_date(items, start_date_str, end_date_str, all_time):
    if all_time:
        return items
        
    filtered = []
    start_date = None
    end_date = None
    
    if start_date_str:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    if end_date_str:
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        
    for item in items:
        valid = True
        item_date = item['date']
        
        if start_date and item_date < start_date:
            valid = False
        # end_date is inclusive for the day, so we add 1 day to it for strict less-than comparison
        if end_date and item_date > (end_date + dateutil.relativedelta.relativedelta(days=1)):
            valid = False
            
        if valid:
            filtered.append(item)
            
    return filtered

def scrape_article_content(url):
    print(f"Scraping content from {url}...")
    response = requests.get(url)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Typically, blog content on Invicti is inside an article tag or a specific div
    # Let's target the main article body. Usually class "w-richtext" or similar.
    # Looking at the previous HTML, the content is inside div with class "w-richtext" or similar rich text wrapper.
    content_divs = soup.find_all('div', class_='w-richtext')
    
    if not content_divs:
        # Fallback to article tag
        article = soup.find('article')
        if article:
            content_divs = [article]
        else:
            # Fallback to body text minus nav/footer
            for tag in soup(['nav', 'footer', 'header', 'script', 'style']):
                tag.decompose()
            return soup.body.get_text(separator='\n', strip=True)

    text_parts = []
    for div in content_divs:
        text_parts.append(div.get_text(separator='\n', strip=True))
        
    return '\n'.join(text_parts)

def process_items(filtered_items, prompt_template_path, output_dir, reports_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
        
    with open(prompt_template_path, 'r', encoding='utf-8') as f:
        prompt_template = f.read()
        
    for i, item in enumerate(filtered_items):
        content = scrape_article_content(item['link'])
        
        # Replace the placeholder with the content
        placeholder = "[PASTE VULNERABILITY REPORT OR TEMPLATE HERE]"
        populated_prompt = prompt_template.replace(placeholder, f"Title: {item['title']}\nLink: {item['link']}\n\nContent:\n{content}")
        
        # Create a safe filename
        safe_title = re.sub(r'[^a-zA-Z0-9_\-]', '_', item['title'].lower())
        filename = f"{item['date'].strftime('%Y-%m-%d')}_{safe_title[:50]}.txt"
        
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(populated_prompt)
        print(f"Saved populated prompt to {filepath}")
        
        # Save raw content to reports directory
        report_filepath = os.path.join(reports_dir, filename)
        with open(report_filepath, 'w', encoding='utf-8') as f:
            f.write(f"Title: {item['title']}\nLink: {item['link']}\n\n{content}")
        print(f"Saved raw content to {report_filepath}")

def main():
    args = parse_args()
    
    if not args.all_time and not args.start_date and not args.end_date:
        print("Please provide --start-date and --end-date, or --all-time.")
        return
        
    rss_url = "https://www.invicti.com/blog/web-security/rss.xml"
    items = fetch_rss_items(rss_url)
    print(f"Found {len(items)} items in RSS feed.")
    
    filtered_items = filter_items_by_date(items, args.start_date, args.end_date, args.all_time)
    print(f"{len(filtered_items)} items match the date criteria.")
    
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prompt_template_path = os.path.join(BASE_DIR, "prompt")
    output_dir = os.path.join(BASE_DIR, "prompts_to_run")
    reports_dir = os.path.join(BASE_DIR, "reports")
    
    process_items(filtered_items, prompt_template_path, output_dir, reports_dir)
    print("Done!")

if __name__ == "__main__":
    main()
