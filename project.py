class market():
    def __init__(self,name,price,quantity):
        self.total=0
        self.name =name
        self.price =price
        self.quantity = quantity

    def additem(self):
        print(self.name)
        print(self.price)
        print(self.quantity)

    def removeitem(self):
        name=input("enter your item name:")
        self.total=self.total-(price*quantity)
        print("your item has been removed")

    def showcart(self):
        self.cart=obj.additem()

    def totalprice(self):
        price = self.price * quantity
        self.total = self.total + price
        print("total amount is", self.total)
print("welcome to D-Mart!")
name=input("enter your item name:")
price=int(input("enter your item price:"))
quantity=int(input("enter your item quantity:"))
obj=market(name,price,quantity)
while True:
    print("1.additem")
    print("2.removeitem")
    print("3.showcart")
    print("4.totalprice")
    print("5.exit")

    choice=int(input("enter your choice"))
    if choice==1:
        obj.additem()
    elif choice==2:
        obj.removeitem()
    elif choice==3:
        obj.showcart()
    elif choice==4:
        obj.totalprice()
    else:
        print("Thank you for shopping with us:")
        break