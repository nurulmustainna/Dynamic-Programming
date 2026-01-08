#kebutuhan unit dan nilai efektivitas
obat = [
    (1, 8),   
    (3, 22), 
    (4, 28), 
    (2, 14),
    (2, 16),  
    (1, 10),
    (1, 9),   
    (1, 8),   
    (3, 20),  
    (1, 7)    
]

nama_obat = [
    "Paracetamol",
    "Favipiravir",
    "Remdesivir",
    "Azithromycin",
    "Dexamethasone",
    "Vitamin C",
    "Vitamin D",
    "Zinc Sulfate",
    "Heparin",
    "Omeprazole"
]

kapasitas = 10
n = len(obat)

dp = [[0 for _ in range(kapasitas + 1)] for _ in range(n + 1)]

for i in range(1, n + 1):
    unit, nilai = obat[i - 1]
    for k in range(kapasitas + 1):
        if unit <= k:
            dp[i][k] = max(dp[i - 1][k],
                           dp[i - 1][k - unit] + nilai)
        else:
            dp[i][k] = dp[i - 1][k]

k = kapasitas
item_terpilih = []
total_berat = 0

for i in range(n, 0, -1):
    if dp[i][k] != dp[i - 1][k]:
        item_terpilih.append(nama_obat[i - 1])
        total_berat += obat[i - 1][0]
        k -= obat[i - 1][0]

# Output
print("Nilai Efektivitas Maksimum :", dp[n][kapasitas])
print("Daftar Obat Terpilih       :", item_terpilih[::-1])
print("Total Kebutuhan Unit      :", total_berat)