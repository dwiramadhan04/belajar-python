def cek_lulus(nilai):
    if nilai >= 60:
        return "Lulus"
    else:
        return "Tidak Lulus"

print(cek_lulus(75))
print(cek_lulus(60))
print(cek_lulus(59))