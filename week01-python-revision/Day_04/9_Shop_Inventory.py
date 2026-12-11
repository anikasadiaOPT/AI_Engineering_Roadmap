class Product:
    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.stock = stock

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, name, price, stock):
        self.products.append(Product(name, price, stock))

    def sell(self,name,qty):
        for product in self.products:
            if product.name == name:
                if product.stock >= qty:
                    product.stock -=qty
                    print(f"Sold {qty} units of '{name}'. Remaining stock: {product.stock}")
                else:
                    print(f"Insufficient stock for '{name}'. Available stock: {product.stock}")
                return
        print(f"Product '{name}' not found in the inventory.")
    
    def low_stock(self, limit):
        low_stock_products = [product for product in self.products if product.stock <= limit]
        if low_stock_products:
            print(f"Products with stock below {limit}:")
            for product in low_stock_products:
                print(f"{product.name} - Stock: {product.stock}")
        else:
            print(f"No products with stock below {limit}.")
    def total_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.stock
        return total

    
inventory = Inventory()
inventory.add_product("Mouse", 20, 10)
inventory.add_product("Laptop", 1000, 5)
inventory.sell("Laptop", 2)     # sold, remaining 3
inventory.sell("Laptop", 10)    # insufficient
inventory.sell("Phone", 1)      # not found, and printed only once
inventory.low_stock(5)          # Laptop (3)
print(inventory.total_value())  # 3*1000 + 10*20 = 3200

    