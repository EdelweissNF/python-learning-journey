#searching market place

#bagian input
search = input()

#1 condition & data baju
if search == "Baju kasual":
   draft = ["Daftar baju kasual:", "1.Kemeja Flanel Oversize", "2.Hoodie Polos", "3.Kaos Lengan Panjang Striped"]
elif search == "Baju formal":
   draft = ["Daftar baju formal:", "1.Kemeja Oxford Polos", "2.Knitwear / Sweter Rajut", "3.Turtleneck"]
elif search == "Baju streetwear":
   draft = ["Daftar baju streetwater:", "1.Jaket Coach", "2.Windbreaker", "3.Kaos Lengan Panjang Graphic"]
   
#2 condition & data celana
if search == "Celana kasual":
   draft = ["Daftar celana kasual:", "1.Celana Chino Slim Fit",  "2.Celana Jeans Straight Cut", "3.Sweatpants"]
elif search == "Celana formal":
   draft = ["Daftar celana kasual:", "1.Celana Bahan Ankle Pants", "2.Celana Dress Trousers", "3.Celana Chino Reguler"]
elif search == "Celana streetwear":
   draft = ["Daftar celana streetwear:", "1.Celana Cargo Jogger", "2.Celana Paraset / Trackpants", "3.Celana Jeans Ripped"]

#loops
for testing in draft:
   print (testing)
