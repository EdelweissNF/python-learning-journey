# ===== KODE ORIGINAL BY USER =====

total = 0
daftar_transaksi = [ ]
jumlah_transaksi = 1

while True:
    answer = input("Lagi transaksi?: ")
    
    if answer.lower( ) == "ya":
        print(f"Transaksi ke -{jumlah_transaksi}")
        answer_nominal = int(input("Masukkan nominal: ")) 
        
        total += answer_nominal
        jumlah_transaksi += 1
        
        print(f"Transaksi: {answer_nominal}")
        print(f"Total sementara: {total}")
        print("======= Transaksi sukses =======")
        
        data_transaksi = { 
        
           "jumlah_transaksi": answer_nominal,
           "total_transaksi": total
           
        }
        
        daftar_transaksi.append(data_transaksi)
        
    elif answer.lower( ) == "tidak":
        break 
        
    else:
         print("Jawab ya atau tidak untuk konfirmasi transaksi: ")
         
         
# ===== FINISHING CODE BY GPT =====

print("\n======= RIWAYAT TRANSAKSI =======")

for data_transaksi in daftar_transaksi:
    print(f"Transaksi: Rp{data_transaksi['jumlah_transaksi']:,}")
    print(f"Total kumulatif: Rp{data_transaksi['total_transaksi']:,}")
    print("-------------------------")

print(f"Jumlah transaksi: {jumlah_transaksi - 1}")
print(f"Total pengeluaran: Rp{total:,}")
