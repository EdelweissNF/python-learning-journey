#im learn with ai(gpt), this code before debugging

products = [
    ["Hoodie", 150000, 4],
    ["Cargo", 280000, 2],
    ["Kaos", 75000, 5],
    ["Jaket", 350000, 3],
    ["Topi", 50000, 6]
]

for product in products:
    name = product[0]
    price = product[1]
    stock = product[2]

    total = price + stock

    if price > 300000:
        category = "Mahal"
    elif price >= 100000:
        category = "Normal"
    elif price < 50000:
        category = "Murah"

    if total > 500000:
        print(f"{name} | Total: {total:,} | Over Budget")
    else:
       print(f"{name} | Total: {total:,} | {category}")

  #after im debugg

products = [
    ["Hoodie", 150000, 3],
    ["Cargo", 280000, 2],
    ["Kaos", 75000, 3],
    ["Jaket", 200000, 2],
    ["Topi", 50000, 1]
]

for product in products:
    name = product[0]
    price = product[1]
    stock = product[2]

    total = price * stock

    if total > 300000:
        category = "Mahal"
    elif total >= 100000:
        category = "Normal"
    elif total < 100000:
        category = "Murah"

    if total > 500000:
        print(f"{name} | Total: {total:,} | Over Budget")
    else:
        print(f"{name} | Total: {total:,} | {category}")

  #expected results

products = [
    ["Hoodie", 150000, 3],
    ["Cargo", 280000, 2],
    ["Kaos", 75000, 3],
    ["Jaket", 200000, 2],
    ["Topi", 50000, 1]
]

for product in products:
    name = product[0]
    price = product[1]
    stock = product[2]

    total = price * stock

    if total > 300000:
        category = "Mahal"
    elif total >= 100000:
        category = "Normal"
    else:
        category = "Murah"

    if total > 500000:
        print(f"{name} | Total: {total:,} | {category} | Over Budget")
    else:
        print(f"{name} | Total: {total:,} | {category}")
