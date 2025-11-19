import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Değişken Tanımlama
# Giriş 1: Metin Zorluğu (0-100 arası)
metin_zorlugu = ctrl.Antecedent(np.arange(0, 101, 1), 'metin_zorlugu')
# Giriş 2: Müsait Zaman (0-120 dakika)
musait_zaman = ctrl.Antecedent(np.arange(0, 121, 1), 'musait_zaman')
# Çıkış: Anlama Düzeyi (%0-100)
anlama_duzeyi = ctrl.Consequent(np.arange(0, 101, 1), 'anlama_duzeyi')

# 2. Üyelik Fonksiyonları
# Metin Zorluğu için ('kolay', 'orta', 'zor')
metin_zorlugu['kolay'] = fuzz.trapmf(metin_zorlugu.universe, [0, 0, 25, 40])
metin_zorlugu['orta'] = fuzz.trimf(metin_zorlugu.universe, [30, 50, 70])
metin_zorlugu['zor'] = fuzz.trapmf(metin_zorlugu.universe, [60, 75, 100, 100])
# Müsait Zaman için ('az', 'yeterli', 'cok')
musait_zaman['az'] = fuzz.trimf(musait_zaman.universe, [0, 0, 45])
musait_zaman['yeterli'] = fuzz.trimf(musait_zaman.universe, [30, 60, 90])
musait_zaman['cok'] = fuzz.trimf(musait_zaman.universe, [75, 120, 120])
# Anlama Düzeyi için ('dusuk', 'orta', 'yuksek')
anlama_duzeyi['dusuk'] = fuzz.trapmf(anlama_duzeyi.universe, [0, 0, 30, 50])
anlama_duzeyi['orta'] = fuzz.trimf(anlama_duzeyi.universe, [40, 60, 80])
anlama_duzeyi['yuksek'] = fuzz.trapmf(anlama_duzeyi.universe, [70, 85, 100, 100])

# 3. Kural Tabanı
kural1 = ctrl.Rule(metin_zorlugu['kolay'] & musait_zaman['az'], anlama_duzeyi['orta'])
kural2 = ctrl.Rule(metin_zorlugu['kolay'] & musait_zaman['yeterli'], anlama_duzeyi['yuksek'])
kural3 = ctrl.Rule(metin_zorlugu['kolay'] & musait_zaman['cok'], anlama_duzeyi['yuksek'])
kural4 = ctrl.Rule(metin_zorlugu['orta'] & musait_zaman['az'], anlama_duzeyi['dusuk'])
kural5 = ctrl.Rule(metin_zorlugu['orta'] & musait_zaman['yeterli'], anlama_duzeyi['orta'])
kural6 = ctrl.Rule(metin_zorlugu['orta'] & musait_zaman['cok'], anlama_duzeyi['yuksek'])
kural7 = ctrl.Rule(metin_zorlugu['zor'] & musait_zaman['az'], anlama_duzeyi['dusuk'])
kural8 = ctrl.Rule(metin_zorlugu['zor'] & musait_zaman['yeterli'], anlama_duzeyi['dusuk'])
kural9 = ctrl.Rule(metin_zorlugu['zor'] & musait_zaman['cok'], anlama_duzeyi['orta'])

# 4. Kontrol Sistemi
okuma_kontrol_sistemi = ctrl.ControlSystem([
    kural1, kural2, kural3, kural4, kural5, kural6, kural7, kural8, kural9
])


# 5. Yardımcı Fonksiyonlar
def get_user_input(prompt, min_val, max_val):
    """
    Kullanıcıdan bir girdi alır, 'q' kontrolü yapar,
    sayısal olup olmadığını ve aralıkta olup olmadığını doğrular.
    """
    while True:
        val_str = input(prompt)
        if val_str.lower() == 'q':
            return None  # Çıkış sinyali
        try:
            val_float = float(val_str)
            if min_val <= val_float <= max_val:
                return val_float  # Geçerli girdi
            else:
                print(f"  [Hata] Lütfen {min_val} ile {max_val} arasında bir değer girin.")
        except ValueError:
            print("  [Hata] Lütfen sayısal bir değer girin (örn: 65.5).")

def interpret_result(consequent_var, result_val):
    """
    Verilen net sonucu (örn: 36.10) en uygun bulanık terime (örn: 'dusuk') çevirir.
    """
    best_term = None
    best_membership = -1
    
    # Çıkış değişkeninin tüm terimleri ('dusuk', 'orta', 'yuksek') arasında döner
    for term_name, term_mf in consequent_var.terms.items():
        # Sonucun, o terimin üyelik fonksiyonundaki karşılığını bulur
        membership = fuzz.interp_membership(consequent_var.universe, term_mf.mf, result_val)
        
        # En yüksek üyelik değerine sahip terimi seçer
        if membership > best_membership:
            best_membership = membership
            best_term = term_name
    return best_term


# 6. Ana Simülasyon Döngüsü
print("=== Mamdani Okuma Anlama Simülatörü ===")
print("Çıkmak için herhangi bir soruda 'q' tuşuna basabilirsiniz.\n")

while True:
    try:
        # 1. Girdileri Al (Doğrulama Fonksiyonu ile)
        
        girdi_zorluk = get_user_input(
            f"Metin Zorluğu ({metin_zorlugu.universe.min()}-{metin_zorlugu.universe.max()}): ", 
            metin_zorlugu.universe.min(), 
            metin_zorlugu.universe.max()
        )
        if girdi_zorluk is None: break

        girdi_zaman = get_user_input(
            f"Müsait Zaman (dk, {musait_zaman.universe.min()}-{musait_zaman.universe.max()}): ", 
            musait_zaman.universe.min(), 
            musait_zaman.universe.max()
        )
        if girdi_zaman is None: break

        # 2. Hesaplamalar (Her yöntem için yeni simülasyon)

        # Centroid
        anlama_duzeyi.defuzzify_method = 'centroid'
        okuma_simulasyonu_c = ctrl.ControlSystemSimulation(okuma_kontrol_sistemi)
        okuma_simulasyonu_c.input['metin_zorlugu'] = girdi_zorluk
        okuma_simulasyonu_c.input['musait_zaman'] = girdi_zaman
        okuma_simulasyonu_c.compute()
        sonuc_centroid = okuma_simulasyonu_c.output['anlama_duzeyi']

        # Bisector
        anlama_duzeyi.defuzzify_method = 'bisector'
        okuma_simulasyonu_b = ctrl.ControlSystemSimulation(okuma_kontrol_sistemi)
        okuma_simulasyonu_b.input['metin_zorlugu'] = girdi_zorluk
        okuma_simulasyonu_b.input['musait_zaman'] = girdi_zaman
        okuma_simulasyonu_b.compute()
        sonuc_bisector = okuma_simulasyonu_b.output['anlama_duzeyi']

        # Mean of Maximum (mom)
        anlama_duzeyi.defuzzify_method = 'mom'
        okuma_simulasyonu_m = ctrl.ControlSystemSimulation(okuma_kontrol_sistemi)
        okuma_simulasyonu_m.input['metin_zorlugu'] = girdi_zorluk
        okuma_simulasyonu_m.input['musait_zaman'] = girdi_zaman
        okuma_simulasyonu_m.compute()
        sonuc_mom = okuma_simulasyonu_m.output['anlama_duzeyi']


        # 3. Sonuçları Yorumla
        yorumlama = interpret_result(anlama_duzeyi, sonuc_centroid)

        # 4. Sonuçları Göster
        print("\n--- TAHMİNİ SONUÇ RAPORU ---")
        print(f"  Girdiler: Zorluk={girdi_zorluk}, Zaman={girdi_zaman} dk")
        print("---------------------------------")
        print(f"  'Centroid' Sonucu: {sonuc_centroid:.2f}%")
        print(f"  Genel Yorumlama:   {yorumlama.upper()}")
        print("---------------------------------")
        print("  Diğer Yöntemler (Karşılaştırma):")
        print(f"  > 'Bisector': {sonuc_bisector:.2f}%")
        print(f"  > 'MOM':      {sonuc_mom:.2f}%\n")
        
        # 'Centroid' sonucunun grafiğini göster
        print("(Sonuç grafiği gösteriliyor... Kapatıp devam edebilirsiniz.)\n")
        anlama_duzeyi.view(sim=okuma_simulasyonu_c)

    except Exception as e:
        print(f"Beklenmedik bir hata oluştu: {e}")
        break

print("\nSimülatör kapatıldı.")