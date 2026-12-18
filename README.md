# ANKARECON

![AnkaRecon](ankarecon.png)


**ANKARECON**, Python ile geliştirilmiş hızlı ve renkli terminal arayüzüne sahip bir veri keşif (Data Recon), CSV doğrulama ve şema analiz aracıdır. 

Büyük veri setleri veya klasör yığınları içerisindeki tüm `.csv` dosyalarını otomatik olarak tespit eder; boş veya hatalı (örneğin API/JSON hata yanıtı dönmüş) dosyaları ayıklar ve sağlam dosyaların sütun yapılarını raporlar.

## Özellikler

- **Otomatik Dizin Tarama:** Belirtilen ana dizin ve tüm alt klasörlerdeki `.csv` dosyalarını tespit eder.
- **Sağlamlık ve Hata Kontrolü:** Boş dosyaları, okuma hatası verenleri ve içeriği JSON hata yanıtıyla başlayan bozuk CSV'leri otomatik ayıklar.
- **Şema ve Veri Önizleme:** Geçerli dosyaların satır sayısını hesaplar, sütun başlıklarını çıkarır ve ilk 3 satırı örnek olarak raporlar.
- **Detaylı Raporlama:** Tarama sonunda 3 ayrı çıktı dosyası üretir:
  - `ankarecon_ozet_raporu.txt` (Tüm dosyaların şema ve örnek veri analizi)
  - `ankarecon_saglam_dosyalar.txt` (Geçerli CSV dosyalarının tam yol listesi)
  - `ankarecon_hatali_dosyalar.txt` (Bozuk dosyalar ve hata nedenleri)

## Gereksinimler

- Python 3.x
- `pandas` kütüphanesi

## Kurulum

```bash
git clone https://github.com/callmefire0/AnkaRecon.git
cd AnkaRecon
pip install -r requirements.txt
```

## Kullanım

**Belirli bir klasörü taramak için:**
```bash
# Linux / macOS
python3 ankarecon.py /hedef/veri/klasoru

# Windows
python ankarecon.py C:\Users\Kullanici\Desktop\veritabanlari
```

**Araç ile taranacak dosyalar aynı dizindeyse:**
```bash
python ankarecon.py
```

## Yasal Uyarı

Bu araç yalnızca yetkili veri analizleri, siber güvenlik araştırmaları ve eğitim amaçlı geliştirilmiştir. Kullanım sorumluluğu tamamen kullanıcıya aittir.

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.

# English:

# ANKARECON

**ANKARECON** is a fast, color-coded CLI data reconnaissance, CSV validation, and schema analysis tool built with Python.

It recursively scans large datasets or directory structures to detect all `.csv` files, filters out empty or corrupted files (such as API/JSON error responses), and generates detailed schema and sample data reports for valid files.

## Features

- **Recursive Directory Scanning:** Automatically detects all `.csv` files across the target directory and all subdirectories.
- **Integrity & Error Filtering:** Identifies and separates empty files, unreadable files, and corrupted CSVs starting with JSON error responses.
- **Schema & Data Preview:** Counts total data rows, extracts column headers, and previews the first 3 records for every valid CSV.
- **Detailed Reporting:** Generates 3 separate output files upon completion:
  - `ankarecon_ozet_raporu.txt` (Full schema analysis and sample records for valid files)
  - `ankarecon_saglam_dosyalar.txt` (Full file path list of valid CSVs)
  - `ankarecon_hatali_dosyalar.txt` (List of corrupted files along with error reasons)

## Requirements

- Python 3.x
- `pandas` library

## Installation

```bash
git clone https://github.com/callmefire0/AnkaRecon.git
cd AnkaRecon
pip install -r requirements.txt
```

## Usage

**To scan a specific directory:**
```bash
# Linux / macOS
python3 ankarecon.py /target/data/folder

# Windows
python ankarecon.py C:\Users\User\Desktop\databases
```

**If the tool is in the same directory as the target files:**
```bash
python ankarecon.py
```

## Legal Disclaimer

This tool is developed strictly for authorized data analysis, cybersecurity research, and educational purposes. The user assumes full responsibility for how this tool is used.

## License

This project is licensed under the [MIT License](LICENSE).

