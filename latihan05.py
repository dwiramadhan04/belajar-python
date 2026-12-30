def hitung_data(daftar):
    jumlah = 0
    for data in daftar:
        jumlah += 1
    return jumlah

print(hitung_data([10, 20, 30]))
print(hitung_data([5, 5, 5, 5, 5]))