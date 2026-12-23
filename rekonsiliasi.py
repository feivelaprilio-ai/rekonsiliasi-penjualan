import csv

data_bank= {}
total_selisih = 0
hasil_rekon = []
with open("mutasi_bank.csv", encoding="utf-8") as m:
    pembaca = csv.DictReader(m)
    for baris in pembaca:
        ref_data = baris["ref"]
        masuk_data = baris["masuk"]
        masuk= int(masuk_data)
        data_bank[ref_data] = data_bank.get(ref_data, 0) + masuk
print(data_bank.values())
total_uang = sum(data_bank.values())
print(total_uang)

with open("penjualan.csv", encoding="utf-8") as p:
    pembaca = csv.DictReader(p)
    for baris in pembaca:
        data_invoice= baris["invoice"]
        data_jumlah= baris["jumlah"]
        jumlah= int(data_jumlah)
        uang_masuk= data_bank.get(data_invoice, 0)
        selisih = jumlah - uang_masuk 
        total_selisih = total_selisih + selisih
        if selisih == 0:
            status = "Lunas"
        elif uang_masuk == 0:
            status = "Belum bayar"
        elif uang_masuk > jumlah:
            status = "Kelebihan bayar"
        else:
            status = "Kurang bayar"
        print(data_invoice,jumlah, uang_masuk, selisih, status)
        hasil_rekon.append([data_invoice,jumlah, uang_masuk, selisih, status])
print(hasil_rekon)
print("total selisih:",total_selisih)

with open("selisih.csv", "w", newline="", encoding="utf-8") as s:
    penulis_selisih = csv.writer(s)
    penulis_selisih.writerow(["invoice","jumlah", "masuk", "selisih", "status"]) #header
    for baris in hasil_rekon:
        penulis_selisih.writerow(baris)