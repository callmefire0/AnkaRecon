import os
import sys
import pandas as pd

# colorcode
YE_BOLD = "\033[1;32m"  # Yeşil (Başarılı / İşlenen)
MA_BOLD = "\033[1;34m"  # Mavi (Bilgi)
SA_BOLD = "\033[1;33m"  # Sarı (Uyarı / Bozuk Dosya)
KA_BOLD = "\033[1;31m"  # Kırmızı (Hata / Banner)
BE_BOLD = "\033[1;37m"  # Beyaz (Alt Bilgi)
RESET = "\033[0m"       # Renk Sıfırlama

def banner_goster():
    ascii_art = r"""
    _    _   _ _  __    _    ____  _____ ____ ___  _   _ 
   / \  | \ | | |/ /   / \  |  _ \| ____/ ___/ _ \| \ | |
  / _ \ |  \| | ' /   / _ \ | |_) |  _|| |  | | | |  \| |
 / ___ \| |\  | . \  / ___ \|  _ <| |__| |__| |_| | |\  |
/_/   \_\_| \_|_|\_\/_/   \_\_| \_\_____\____\___/|_| \_|
"""
    print(f"{KA_BOLD}{ascii_art}{RESET}")
    print(f"  {BE_BOLD}[ ANKA TEAM ]{RESET} - {MA_BOLD}Data Recon, CSV Filter & Schema Analyzer by FIRE{RESET}")
    print(f"  {'='*62}\n")

def ankarecon_calistir(ana_klasor):
    banner_goster()

    if not os.path.exists(ana_klasor):
        print(f"{KA_BOLD}[HATA]{RESET} '{ana_klasor}' klasörü bulunamadı!")
        return

    print(f"{MA_BOLD}[*]{RESET} Hedef dizin taranıyor, toplam CSV sayısı hesaplanıyor...")
    
    tum_csvler = []
    for kok_dizin, _, dosyalar in os.walk(ana_klasor):
        for d in dosyalar:
            if d.lower().endswith('.csv'):
                tum_csvler.append(os.path.join(kok_dizin, d))

    toplam_dosya = len(tum_csvler)
    if toplam_dosya == 0:
        print(f"{KA_BOLD}[!]{RESET} Belirtilen dizinde hiç CSV dosyası bulunamadı.")
        return

    print(f"{MA_BOLD}[+]{RESET} Toplam {toplam_dosya} adet CSV tespit edildi. Veriler taraniyor ve ayıklama başlıyor...\n")

    saglam_dosyalar = []
    hatali_dosyalar = []
    genel_toplam_satir = 0
    islenen_sayisi = 0

    cikti_rapor = "ankarecon_ozet_raporu.txt"
    saglam_liste_dosyasi = "ankarecon_saglam_dosyalar.txt"
    hatali_liste_dosyasi = "ankarecon_hatali_dosyalar.txt"

    with open(cikti_rapor, "w", encoding="utf-8") as rapor_f:
        rapor_f.write("=== ANKARECON | DATA RECON, SAĞLAMLIK & SCHEMA ANALYZER ===\n")
        rapor_f.write(f"Taranan Hedef Dizin : {os.path.abspath(ana_klasor)}\n")
        rapor_f.write(f"Tespit Edilen CSV   : {toplam_dosya}\n")
        rapor_f.write("="*65 + "\n\n")

        son_klasor = None

        for tam_yol in tum_csvler:
            islenen_sayisi += 1
            dosya_adi = os.path.basename(tam_yol)
            klasor_yolu = os.path.dirname(tam_yol)
            klasor_adi = os.path.relpath(klasor_yolu, ana_klasor)

            # ilerleme cubugu
            yuzde = int((islenen_sayisi / toplam_dosya) * 100)
            sys.stdout.write(f"\r[{YE_BOLD}{islenen_sayisi}/{toplam_dosya}{RESET}] (%{yuzde}) Analiz ediliyor: {dosya_adi[:35]:<35}")
            sys.stdout.flush()

            # saglamlik ve bozuk json kontrol
            bozuk_mu = False
            hata_nedeni = ""
            satir_sayisi = 0

            try:
                with open(tam_yol, "r", encoding="utf-8", errors="ignore") as f:
                    ilk_satir = f.readline().strip()
                    if not ilk_satir:
                        bozuk_mu = True
                        hata_nedeni = "Dosya tamamen boş"
                    elif ilk_satir.startswith('{"database_id"') or ilk_satir.startswith('{'):
                        bozuk_mu = True
                        hata_nedeni = "JSON hata yanıtı içeriyor"
                    else:
                        # satir say
                        satir_sayisi = sum(1 for _ in f)
            except Exception as e:
                bozuk_mu = True
                hata_nedeni = f"Okuma hatası: {str(e)}"

            if bozuk_mu:
                hatali_dosyalar.append((tam_yol, hata_nedeni))
                continue

            # saglam dosyayi listeye ve genel satir sayacina ekle
            saglam_dosyalar.append(tam_yol)
            genel_toplam_satir += satir_sayisi

            # ornek veri analizi
            if klasor_adi != son_klasor:
                rapor_f.write(f"\n{'='*65}\n")
                rapor_f.write(f"ALT DİZİN / VERİTABANI: {klasor_adi}\n")
                rapor_f.write(f"{'='*65}\n")
                son_klasor = klasor_adi

            rapor_f.write(f"\nDosya Adı        : {dosya_adi}\n")
            rapor_f.write(f"Tam Yol          : {tam_yol}\n")
            rapor_f.write(f"Veri Satır Sayısı: {satir_sayisi:,}\n")
            rapor_f.write(f"{'-'*35}\n")

            try:
                df = pd.read_csv(tam_yol, nrows=3)
                rapor_f.write(f"Sütun Başlıkları : {', '.join(list(df.columns))}\n\n")
                rapor_f.write("Örnek Kayıtlar (İlk 3 Satır):\n")
                rapor_f.write(df.to_string(index=False) + "\n")
            except Exception as e:
                rapor_f.write(f"Pandas Önizleme Hatası: {str(e)}\n")

            rapor_f.write(f"\n{'.'*45}\n")

        # genel ozet
        rapor_f.write(f"\n{'#'*65}\n")
        rapor_f.write("ANKARECON OPERASYON ÖZETİ\n")
        rapor_f.write(f"Toplam Taranan Dosya     : {toplam_dosya}\n")
        rapor_f.write(f"Sağlam (Geçerli) Dosya   : {len(saglam_dosyalar)}\n")
        rapor_f.write(f"Hatalı / Boş Dosya       : {len(hatali_dosyalar)}\n")
        rapor_f.write(f"Toplam Geçerli Veri Satırı: {genel_toplam_satir:,}\n")
        rapor_f.write(f"{'#'*65}\n")

    # kayit
    with open(saglam_liste_dosyasi, "w", encoding="utf-8") as f:
        for yol in saglam_dosyalar:
            f.write(yol + "\n")

    with open(hatali_liste_dosyasi, "w", encoding="utf-8") as f:
        for yol, neden in hatali_dosyalar:
            f.write(f"{yol}  -->  [{neden}]\n")

    # ozet
    print(f"\n\n{YE_BOLD}[✓] ANKARECON KEŞİF İŞLEMİ TAMAMLANDI!{RESET}")
    print("-" * 62)
    print(f"{MA_BOLD}Toplam Taranan CSV :{RESET} {toplam_dosya}")
    print(f"{YE_BOLD}Sağlam Dosya       :{RESET} {len(saglam_dosyalar)} -> ({saglam_liste_dosyasi})")
    print(f"{SA_BOLD}Hatalı/Boş Dosya   :{RESET} {len(hatali_dosyalar)} -> ({hatali_liste_dosyasi})")
    print(f"{MA_BOLD}Toplam Veri Satırı :{RESET} {genel_toplam_satir:,} satır")
    print(f"{MA_BOLD}Detaylı Rapor      :{RESET} {cikti_rapor}")
    print("-" * 62)

if __name__ == "__main__":
    hedef_klasor = sys.argv[1] if len(sys.argv) > 1 else "."
    ankarecon_calistir(hedef_klasor)
