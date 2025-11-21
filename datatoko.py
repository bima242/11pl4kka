import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Baca file CSV utama
df = pd.read_csv("Data_Penjualan_Toko_Online.csv")

# 2. Cek data awal
print("Data Awal:")
print(df.head())

# 3. Bersihkan data jika ada nilai kosong
df = df.dropna()

# 4. Tambahkan kolom 'Diskon' = 10% dari harga
df['Diskon'] = 0.10

# 5. Hitung kolom 'Pendapatan Bersih'
df['Pendapatan Bersih'] = df['Pendapatan'] - (df['Pendapatan'] * df['Diskon'])

# 6. Tampilkan hasil ringkasan
print("\nData dengan kolom Diskon dan Pendapatan Bersih:")
print(df[['Produk', 'Pendapatan', 'Diskon', 'Pendapatan Bersih']].head())

# 7. Buat grafik batang untuk menampilkan Pendapatan Bersih tiap produk
plt.figure(figsize=(8,5))
sns.barplot(data=df, x='Produk', y='Pendapatan Bersih', estimator=sum, ci=None)
plt.title('Pendapatan Bersih per Produk')
plt.xlabel('Produk')
plt.ylabel('Total Pendapatan Bersih')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 8. Simpan hasil ke file CSV baru
df.to_csv("analisis_diskon.csv", index=False)
print("\nHasil analisis telah disimpan ke file: analisis_diskon.csv")
# 9. Selesai
