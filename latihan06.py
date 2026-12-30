def hitung_lulus(daftar):
    jumlah = 0
    for data in daftar:
        if data >= 60:
            jumlah += 1
        return jumlah

print(hitung_lulus([65, 50, 80, 59, 90]))
print(hitung_lulus([60, 40]))