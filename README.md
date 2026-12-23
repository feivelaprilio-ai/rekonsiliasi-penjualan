# Rekonsiliasi Penjualan vs Mutasi Bank
Script Python ini mencocokkan penjualan dengan mutasi bank, lalu memberikan status pembayaran ke masing-masing invoice dan menandai selisihnya.

## Input
- `mutasi_bank.csv`: kolom `masuk` dan `ref`
- `penjualan.csv`: kolom `invoice` dan `jumlah`
- Satu invoice boleh dibayar lebih dari sekali (cicilan)

## Output
- `selisih.csv`: kolom `invoice`, `jumlah`, `masuk`, `selisih`, `status`
- Rumus: `selisih = jumlah - masuk`

## Status
- Lunas: jika `selisih` = 0
- Belum bayar: jika `masuk` = 0
- Kelebihan bayar: jika kolom `masuk` lebih besar dari kolom `jumlah`
- Kurang bayar: jika kolom `masuk` lebih dari 0 dan kurang dari kolom `jumlah`

## Cara Jalan
Pastikan `rekonsiliasi.py`, `penjualan.csv`, dan `mutasi_bank.csv` berada di dalam satu folder yang sama. Buka terminal di folder tersebut, lalu jalankan:

```bash
python rekonsiliasi.py
```

## Contoh Output
```csv
invoice,jumlah,masuk,selisih,status
INV01,500000,500000,0,Lunas
INV02,750000,750000,0,Lunas
INV03,300000,0,300000,Belum bayar
INV04,1200000,1200000,0,Lunas
INV05,400000,400000,0,Lunas
INV06,600000,0,600000,Belum bayar
INV07,900000,900000,0,Lunas
INV08,250000,250000,0,Lunas
```
