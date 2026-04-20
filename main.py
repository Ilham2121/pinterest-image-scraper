import sys
import argparse
from scraper import PinterestScraper
from downloader import ImageDownloader

def main():
    # Provide an interactive prompt if the user just runs `python main.py`
    if len(sys.argv) == 1:
        print("=== Pinterest Image Scraper ===")
        keyword = input("Enter search keyword: ").strip()
        max_images_input = input("Enter max images to download (default 50): ").strip()
        max_images = int(max_images_input) if max_images_input.isdigit() else 50
        output_dir = "dataset_output"
    else:
        parser = argparse.ArgumentParser(description="Pinterest Image Scraper")
        parser.add_argument("--keyword", type=str, required=True, help="Search keyword on Pinterest")
        parser.add_argument("--max_images", type=int, default=50, help="Maximum number of images to download")
        parser.add_argument("--output_dir", type=str, default="dataset_output", help="Root directory for dataset")
        
        args = parser.parse_args()
        keyword = args.keyword
        max_images = args.max_images
        output_dir = args.output_dir
    
    if not keyword:
        print("[!] Keyword cannot be empty.")
        return

    print(f"\n[*] Initializing Pinterest scraper for keyword: '{keyword}'")
    
    # 1. Scrape URLs
    try:
        scraper = PinterestScraper(keyword=keyword, max_images=max_images)
        image_urls = scraper.scrape()
    except Exception as e:
        print(f"[!] Critical error during scraping: {e}")
        return
    
    if not image_urls:
        print("[!] No image URLs found. Exiting.")
        return
        
    print(f"[*] Extracted {len(image_urls)} high-resolution URLs. Proceeding to download.")
    
    # 2. Download Images concurrently
    downloader = ImageDownloader(output_dir=output_dir)
    downloader.download_all(image_urls=image_urls, keyword=keyword)

if __name__ == "__main__":
    main()
