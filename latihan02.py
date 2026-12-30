daftar_nilai = [65, 50, 80, 59, 90]
jumlah_lulus = 0

for nilai in daftar_nilai:
    if nilai >= 60:
        jumlah_lulus = jumlah_lulus + 1
        print(nilai)

print("Jumlah yang lulus:", jumlah_lulus)