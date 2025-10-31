import numpy as np

# --- Devre Tanımı (Örnek DC Devre) ---
# Düğüm Gerilimleri Yöntemi (Nodal Analysis)
# Devre, 'G * V = I' şeklinde matris formunda temsil edilir.
# G = İletkenlik (Gerilim) Matrisi
# V = Bilinmeyen Düğüm Gerilimleri Vektörü (V1, V2, V3, ...)
# I = Akım Kaynakları Vektörü (Bağımsız kaynakların net akımı)

# Örnek Devre: 3 adet bilinmeyen düğüm gerilimi (V1, V2, V3) olan bir devre olsun.
# (Bir düğüm referans (toprak, V0=0) olarak kabul edilmiştir.)

## 1. İletkenlik Matrisi (G)
# G matrisi (N x N boyutunda, N = bilinmeyen düğüm sayısı) 
# Düğüm Gerilimleri Yöntemi kurallarına göre doldurulur.
# G[i][i] = i. düğüme bağlı tüm iletkenliklerin (1/R) toplamı.
# G[i][j] = i. ve j. düğümleri arasındaki iletkenliğin negatifi.

# Örnek değerler (Sizin devre parametrelerinize göre değişecektir):
# R1=10Ω, R2=20Ω, R3=30Ω, R4=40Ω, R5=50Ω
# 
# Düğüm 1: 1/R1 + 1/R2 + 1/R3 = 1/10 + 1/20 + 1/30 = 0.1833
# Düğüm 2: 1/R2 + 1/R4 + 1/R5 = 1/20 + 1/40 + 1/50 = 0.115
# Düğüm 3: 1/R3 + 1/R5 + 1/R6 = ...
# 
# Basit bir 2 düğümlü devre örneği yapalım:
# R1=10, R2=5, R3=2, I1=5A, I2=2A (R1 -> V1'den toprağa, R2 -> V1'den V2'ye, R3 -> V2'den toprağa)

# 2 Düğümlü Örnek (G11=1/10+1/5, G22=1/5+1/2, G12=G21=-1/5)
G = np.array([
    [1/10 + 1/5, -1/5],      # Düğüm 1 denklemi
    [-1/5,       1/5 + 1/2]  # Düğüm 2 denklemi
])

## 2. Akım Kaynakları Vektörü (I)
# I vektörü (N x 1 boyutunda)
# I[i] = i. düğüme giren bağımsız akım kaynaklarının cebirsel toplamı.
# Eğer bir gerilim kaynağı varsa, o kaynaktan gelen akım da denklemde yerini alır (Süper düğüm vb. yöntemlerle).

# Örnek değerler (I1=5A Düğüm 1'e giriyor, I2=2A Düğüm 2'den çıkıyor)
I = np.array([
    5.0,  # Düğüm 1'e giren net akım (+5A)
    -2.0  # Düğüm 2'ye giren net akım (-2A)
])

# --- Çözüm Kısmı ---

try:
    # NumPy'ın lineer denklem çözücüsü kullanılır (G * V = I, V = G^(-1) * I)
    V = np.linalg.solve(G, I)

    # --- Sonuçların Gösterilmesi ---
    print("--- Devre Analizi Sonuçları (Düğüm Gerilimleri Yöntemi) ---")
    print(f"\nİletkenlik Matrisi (G):\n{G}")
    print(f"\nAkım Kaynakları Vektörü (I):\n{I}")

    # Düğüm gerilimleri sonuçlarını güzelce formatlayıp yazdıralım
    print("\nÇözülen Düğüm Gerilimleri (Volt):")
    for i, gerilim in enumerate(V):
        print(f"V{i+1}: {gerilim:.4f} V")

    # Kontrol: İlk denklemi kontrol edelim (G[0,0]*V1 + G[0,1]*V2 == I[0])
    kontrol = G @ V  # Matris çarpımı G * V
    print(f"\nKontrol (G * V vektörü): {kontrol}")
    print(f"Beklenen (I vektörü):     {I}")

except np.linalg.LinAlgError:
    print("\nHATA: Matris tekil (singular). Devrenin çözülebilmesi için daha fazla bilgi/kaynak eklenmesi gerekebilir.")
except Exception as e:
    print(f"\nBeklenmedik bir hata oluştu: {e}")