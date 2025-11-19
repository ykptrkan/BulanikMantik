# Bulanık Mantık Okuma Anlama Sistemi (Python)

Bu proje, Python ve `scikit-fuzzy` kütüphanesi kullanılarak oluşturulmuş basit bir **Mamdani Tipi Bulanık Mantık** sistemidir. Sistem, bir metnin zorluğuna ve okumak için ayrılan zamana göre, o metinden elde edilecek tahmini anlama düzeyini hesaplar.

## Gereksinimler

* [Python 3.8+](https://www.python.org/downloads/)
* `pip` (Python Paket Yöneticisi - Genellikle Python ile birlikte gelir)

## Kurulum Adımları

Bu adımlar, projenin sıfırdan kurulumunu ve çalıştırılmasını gösterir.

### 1. Python Kurulumu (Eğer Yüklü Değilse)

1.  [python.org/downloads/](https://www.python.org/downloads/) adresine gidin ve en son Python sürümünü indirin.
2.  Yükleyiciyi çalıştırırken, yükleme ekranının en altındaki **"Add Python to PATH"** (veya "Python'u PATH'e Ekle") kutucuğunu **mutlaka işaretleyin**.
3.  "Install Now" diyerek kurulumu tamamlayın.

### 2. Proje Dosyalarını Hazırlama

1.  Bu projeyi (örn. `BulanikSistemlerProjesi` olarak) bir klasöre indirin veya klonlayın.
2.  Bilgisayarınızda "Komut İstemi" (`cmd`) veya "PowerShell" uygulamasını açın.
3.  `cd` (change directory) komutunu kullanarak proje klasörünüze gidin:
    ```bash
    # Örnek: Projeniz Masaüstündeyse
    cd C:\Kullanicilar\<Adiniz>\Desktop\BulanikSistemlerProjesi
    ```

### 3. Sanal Ortam (Virtual Environment) Kurulumu

Proje kütüphanelerini sisteminizden ayırmak için bir sanal ortam (virtual environment) oluşturmak en iyi yöntemdir.

1.  Proje klasörünüzdeyken, `venv` adında bir sanal ortam oluşturun:
    ```bash
    python -m venv venv
    ```

### 4. Sanal Ortamı Aktif Etme

Kütüphaneleri kurmadan önce bu ortamı "açmanız" (aktif etmeniz) gerekir.

* **Windows'ta (Komut İstemi - `cmd` kullanarak):**
    ```bash
    .\venv\Scripts\activate
    ```
    *Not: Eğer PowerShell kullanıyorsanız ve `UnauthorizedAccess` hatası alırsanız, `cmd` kullanın veya Çözüm-2'yi uygulayın.*

* **macOS / Linux'ta:**
    ```bash
    source venv/bin/activate
    ```

* Başarılı olduğunda, komut satırınızın başında `(venv)` yazısını göreceksiniz.

### 5. Gerekli Kütüphaneleri Yükleme

Projenin ihtiyaç duyduğu kütüphaneleri `requirements.txt` dosyasını kullanarak yükleyin:

```bash
pip install -r requirements.txt
```
### 6. Sistemi Çalıştırma

Tüm kütüphaneler yüklendikten sonra, sanal ortamınız hala aktifken ((venv) yazısı görünürken) ana Python script'ini çalıştırın:

```bash
python code.py
```

## Beklenen Çıktı

Program çalıştığında simülatör başlayacaktırç Sizden sırayla girdiler isteyecektir:

```bash
=== Mamdani Okuma Anlama Simülatörü (v2.0) ===
Çıkmak için herhangi bir soruda 'q' tuşuna basabilirsiniz.

Metin Zorluğu (0-100): 65
Müsait Zaman (dk, 0-120): 40
```

Girdileri sağladıktan sonra, program size bir sonuç raporu ve bir grafik penceresi sunacaktır:

```bash
--- TAHMİNİ SONUÇ RAPORU ---
  Girdiler: Zorluk=65.0, Zaman=40.0 dk
---------------------------------
  'Centroid' Sonucu: 36.10%
  Genel Yorumlama:   DUSUK
---------------------------------
  Diğer Yöntemler (Karşılaştırma):
  > 'Bisector': 34.58%
  > 'MOM':      21.50%

(Sonuç grafiği gösteriliyor... Kapatıp devam edebilirsiniz.)
```
