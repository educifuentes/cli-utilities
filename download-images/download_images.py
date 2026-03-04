#!/usr/bin/env python3
import os
import sys
import argparse
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def setup_arguments():
    """Configure and parse command line arguments."""
    parser = argparse.ArgumentParser(description="Download high-resolution images from a gallery URL.")
    parser.add_argument("url", help="The URL of the gallery to download images from")
    parser.add_argument(
        "-o", "--output", 
        help="Optional output folder name in the current directory. Defaults to the last part of the URL.",
        default=None
    )
    return parser.parse_args()

def prepare_output_folder(url, output_folder):
    """Determine the output folder name and create it if it doesn't exist."""
    if not output_folder:
        # Extract folder name from the URL or fallback to default
        output_folder = url.strip('/').split('/')[-1] or "gallery_download"
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    return output_folder

def fetch_page_content(url, headers):
    """Fetch the HTML content of the target URL."""
    print(f"Connecting to: {url}")
    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Error: Could not reach URL. {e}")
        sys.exit(1)

def extract_image_url(img_tag):
    """Extract the best possible image URL from an img tag."""
    # Prioritize high-res attributes (data-src, srcset) used by photography sites
    img_url = img_tag.get('data-src') or img_tag.get('srcset') or img_tag.get('src')
    
    if not img_url or any(x in img_url.lower() for x in ['logo', 'icon', 'avatar', 'pixel']):
        return None

    # Handle srcset (pick the last/largest URL)
    if "," in img_url:
        img_url = img_url.split(",")[-1].strip().split(" ")[0]
        
    return img_url

def download_image(full_url, folder_name, headers):
    """Download a single image given its full URL."""
    # Strip URL parameters for a clean filename
    clean_filename = full_url.split("/")[-1].split("?")[0]
    
    # Basic fallback if there's no valid filename
    if not clean_filename:
        clean_filename = "image_download"
        
    save_path = os.path.join(folder_name, clean_filename)
    
    try:
        img_data = requests.get(full_url, headers=headers, timeout=10).content
        with open(save_path, 'wb') as f:
            f.write(img_data)
        print(f"  [✓] Saved: {clean_filename}")
        return True
    except Exception as e:
        print(f"  [✗] Failed: {full_url} - {e}")
        return False

def download_gallery(url, output_folder=None):
    """Main process to download a gallery of images."""
    folder_name = prepare_output_folder(url, output_folder)
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    html_content = fetch_page_content(url, headers)
    if not html_content:
        return
        
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Target all image elements
    img_tags = soup.find_all('img')
    print(f"Scanning {len(img_tags)} elements for high-res photos...")
    
    count = 0
    for img in img_tags:
        img_url = extract_image_url(img)
        if not img_url:
            continue
            
        full_url = urljoin(url, img_url)
        
        # Filter for standard image formats
        if any(ext in full_url.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp']):
            if download_image(full_url, folder_name, headers):
                count += 1

    print(f"\nFinished! {count} images saved in folder: {folder_name}")

def main():
    args = setup_arguments()
    download_gallery(args.url, args.output)

if __name__ == "__main__":
    main()