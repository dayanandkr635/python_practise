class product:
     def __init__(self, product_id, product_name, product_price):
         self.product_id = product_id
         self.product_name = product_name
         self.product_price = product_price

     def display(self):
         print("Product ID:", self.product_id)
         print("Product Name:", self.product_name)
         print("Product Price:", self.product_price)
         print("____________________________________")

s1 = product(1, "Laptop", 1000)
s2 = product(2, "Mouse", 25)
s3 = product(3, "Keyboard", 75)
s1.display()
s2.display()
s3.display()

