# ==============================
# ส่วนที่ 1: Procedural Programming
# ==============================
product_list = []

def add_product(product_list, name, quantity):
    product = {"name": name, "quantity": quantity}
    product_list.append(product)

def show_products(product_list):
    print("\n[Procedural] Product List:")
    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product['name']} - {product['quantity']} units")

# --- ตัวอย่างการใช้งาน (ใช้ Smartphone/Earbuds) ---
add_product(product_list, "Smartphone Ultra X", 5)
add_product(product_list, "Wireless Earbuds Pro", 10)
show_products(product_list)


# ==============================
# ส่วนที่ 2: OOP Store
# ==============================
class ProductStore:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

class Store:
    def __init__(self):
        self.__products = []

    def add_product(self, name, quantity):
        product = ProductStore(name, quantity)
        self.__products.append(product)

    def show_products(self):
        print("\n[OOP Store] Product List:")
        for product in self.__products:
            print(f"สินค้า: {product.name}, จำนวน: {product.quantity}")

# --- ตัวอย่างการใช้งาน (ใช้ Smartphone/Earbuds) ---
my_store = Store()
my_store.add_product("Smartphone Ultra X", 5)
my_store.add_product("Wireless Earbuds Pro", 10)
my_store.show_products()


# ==============================
# ส่วนที่ 3: OnlineShop
# ==============================
class Product:
    def __init__(self, name, description, price):
        self.name = name
        self.description = description
        self.price = price

class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.cart = []
        self.past_orders = []

class OnlineShop:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def addingItemsToCart(self, customer, product, quantity):
        customer.cart.append({"product": product, "quantity": quantity})
        print(f"เพิ่ม {product.name} x{quantity} ลงในตะกร้าของ {customer.name}")

    def checkout(self, customer):
        if not customer.cart:
            print("ตะกร้าว่าง")
            return
        total_price = sum(item["product"].price * item["quantity"] for item in customer.cart)
        order_id = len(customer.past_orders) + 1
        order = {"order_id": order_id, "items": customer.cart.copy(), "total": total_price}
        customer.past_orders.append(order)
        customer.cart.clear()
        print(f"{customer.name} ชำระเงินเรียบร้อย ยอดรวม: {total_price} บาท (Order ID: {order_id})")

    def orderTracking(self, customer, order_id):
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print(f"รายละเอียด Order ID {order_id}:")
                for item in order["items"]:
                    print(f"- {item['product'].name} x{item['quantity']}")
                print(f"ยอดรวม: {order['total']} บาท")
                return
        print(f"ไม่พบคำสั่งซื้อ Order ID {order_id}")


# --- ตัวอย่างการใช้งาน OnlineShop (ตามที่คุณส่งมา) ---
shop = OnlineShop("Gadget World", "www.gadgetworld.com")

p1 = Product("Smartphone Ultra X", "สมาร์ทโฟนเรือธง หน้าจอ 6.8 นิ้ว", 25900)
p2 = Product("Wireless Earbuds Pro", "หูฟังไร้สายตัดเสียงรบกวน", 5900)
shop.add_product(p1)
shop.add_product(p2)

cust1 = Customer("กานต์รวี", "kanrawee@example.com", "เชียงใหม่")

shop.addingItemsToCart(cust1, p1, 1)
shop.addingItemsToCart(cust1, p2, 2)

shop.checkout(cust1)
shop.orderTracking(cust1, 1)
