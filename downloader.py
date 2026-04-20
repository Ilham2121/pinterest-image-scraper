import os
import json
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

class ImageDownloader:
    def __init__(self, output_dir="dataset_output"):
        self.output_dir = output_dir

    def download_image(self, url, keyword, index):
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            "Referer": "https://id.pinterest.com/",
            "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8"
        }
        
        # Tolak by extension
        if url.lower().endswith((".gif", ".mp4", ".webp")):
            print(f"[!] Ditolak (Ekstensi Dinamis): {url}")
            return None, url, False
            
        try:
            # Added a timeout and stream true for robustness
            response = requests.get(url, headers=headers, stream=True, timeout=10)
            
            # Fallback mechanism if 403 Forbidden or 404 Not Found returns for /originals/ 
            if response.status_code in [403, 404] and "/originals/" in url:
                fallback_url = url.replace("/originals/", "/736x/")
                print(f"[*] Fallback untuk {url} -> {fallback_url}")
                response = requests.get(fallback_url, headers=headers, stream=True, timeout=10)
                if response.status_code == 200:
                    url = fallback_url
                    
            if response.status_code == 200:
                # Cek dari Content-Type untuk memastikan bukan animasi/video
                content_type = response.headers.get("Content-Type", "").lower()
                if "gif" in content_type or "video" in content_type or "webp" in content_type:
                    print(f"[!] Ditolak (Content-Type {content_type}): {url}")
                    return None, url, False
                    
                # Extract original extension or default to .jpg
                ext = url.split(".")[-1]
                if ext.lower() not in ["jpg", "jpeg", "png"]:
                    ext = "jpg"
                    
                local_filename = f"{keyword}_{index}.{ext}"
                target_path = os.path.join(self.output_dir, keyword, local_filename)
                
                with open(target_path, "wb") as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
                return local_filename, url, True
            else:
                # E.g. Skipping 404 or broken URLs
                print(f"[!] Failed to download (Status {response.status_code}): {url}")
                return None, url, False
        except requests.exceptions.RequestException as e:
            # Handling timeout or connection error
            print(f"[!] Network error downloading {url}: {e}")
            return None, url, False

    def download_all(self, image_urls, keyword):
        keyword_dir = os.path.join(self.output_dir, keyword)
        os.makedirs(keyword_dir, exist_ok=True)
        
        metadata_map = {}
        successful_downloads = 0

        print(f"[*] Starting concurrent downloads for {len(image_urls)} images...")
        
        # Use ThreadPoolExecutor to speed up downloads
        with ThreadPoolExecutor(max_workers=5) as executor:
            future_to_url = {
                executor.submit(self.download_image, url, keyword, idx): url 
                for idx, url in enumerate(image_urls, start=1)
            }
            
            for future in as_completed(future_to_url):
                local_filename, url, success = future.result()
                if success:
                    metadata_map[local_filename] = url
                    successful_downloads += 1

        # Save metadata.json linking local filename with source
        metadata_path = os.path.join(keyword_dir, "metadata.json")
        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata_map, f, indent=4)
            
        print(f"[*] Successfully downloaded {successful_downloads}/{len(image_urls)} images to {keyword_dir}/")
        print(f"[*] Metadata saved to {metadata_path}")
