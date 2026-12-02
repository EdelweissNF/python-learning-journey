#input
barang_1 = input()
harga_1 = int(input())
stock_1 = int(input())
harga_2 = (f"{harga_1:,}")

#list & loop
for testing in barang_1, harga_1, stock_1:
   print(testing)

#condition
if harga_1 > 100000:
   calculated_1 = harga_1 * stock_1 
elif harga_1 >= 75000:
   calculated_2 = harga_1 * stock_1 
elif harga_1 >= 50000:
   calculated_3 = harga_1 * stock_1 
elif harga_1 >= 30000:
   calculated_4 = harga_1 * stock_1 

#condition 2
if calculated_1 > 300000:
   print(f"Nama barang: {barang_1}")
   print(f"Harga total: {calculated_1:,}")
   print(f"Jumlah barang: {stock_1}")
   print("Kemahalan bos")
