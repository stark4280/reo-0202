products = []


def add_product():
    product_id = input("Ürün ID: ")
    product_name = input("Ürün adı: ")
    manufacturer = input("Üretici: ")
    stock_quantity = int(input("Ürün adedi: "))
    shelf = input("Raf bilgisi: ")
    price = float(input("Fiyat: "))
    category = input("Ürün kategorisi: ")

    product = {
        "product_id": product_id,
        "product_name": product_name,
        "manufacturer": manufacturer,
        "stock_quantity": stock_quantity,
        "shelf": shelf,
        "price": price,
        "category": category,
    }

    products.append(product)
    print(f"{product['product_name']} ürünü başarıyla eklendi.")

add_product()
