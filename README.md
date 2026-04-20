# Pinterest Image Scraper

Aplikasi berbasis Python untuk men-scrape dan mengunduh gambar resolusi tinggi dari Pinterest berdasarkan kata kunci (keyword) secara otomatis.

## Fitur
- **Resolusi Asli (High Quality):** Mendapatkan dan mengunduh gambar dalam resolusi `/originals/`.
- **Auto Fallback:** Secara otomatis mencoba mengunduh kualitas terbesar berikutnya (`/736x/`) apabila kualitas orisinal diblokir (403 Forbidden).
- **Format Filter Strict:** Hanya mengunduh gambar statis (JPG, JPEG, PNG). File dinamis atau video seperti GIF, MP4, dan WebP akan ditolak.
- **Unduhan Multithreading:** Menggunakan `ThreadPoolExecutor` untuk paralelisasi proses pengunduhan gambar yang sangat cepat.
- **Anti-Bot Bypass:** Mensimulasikan scrolling selayaknya manusia menggunakan rentang waktu acak dan konfigurasi header browser khusus (`Incognito` mode).

## Persyaratan (Prerequisites)
Pastikan Anda sudah menginstal:
- Python 3.9+ 
- Google Chrome browser.

## Instalasi
1. Clone repositori ini atau tempatkan ke direktori Anda.
2. Buka PowerShell atau terminal Anda dan arahkan ke direktori root.
3. Instal library pihak ketiga menggunakan pip:
   ```bash
   pip install -r requirements.txt
   ```

## Penggunaan

### Interaktif (Rekomendasi)
Panggil skrip langsung dari terminal, dan jawab prompt interaktifnya:
```bash
python main.py
```

### Melalui Argumen Baris Perintah
Sematkan argumen langsung di akhir commandline:
```bash
python main.py --keyword "vintage cars" --max_images 100 --output_dir "dataset_output"
```

## Hasil
Gambar beserta metadata asalnya akan disimpan otomatis secara rapi di dalam:
`dataset_output/<kata_kunci>/`

Di dalam folder tersebut Anda juga akan menemukan file `metadata.json` yang menghubungkan nama file lokal dengan URL sumber Pinterest.
