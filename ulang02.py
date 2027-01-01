def hitung_tidak_lulus(daftar):
    jumlah = 0
    for nilai in daftar:
        if nilai < 60:
            jumlah = jumlah + 1
    return jumlah

print(hitung_tidak_lulus([65, 50, 80, 59, 90]))