class bank():
    def __init__(self,number,name,address,mobnum,DOB):
        self.number=number
        self.name=name
        self.address=address
        self.mobnum=mobnum
        self.DOB=DOB
        self.balance=0
        print("hello",self.name,"cong!, your account created successfully")

    def show_account(self):
        print(self.number)
        print(self.name)
        print(self.address)
        print(self.mobnum)
        print(self.DOB)

    def deposit(self):
        amount=int(input("enter amount:"))
        self.balance=self.balance+amount
        print("Amount is deposited sucessfully",amount)
    def withdraw(self):
        withdraw=int(input("enter withdraw amount:"))
        self.balance=self.balance-withdraw
        print("Amount is withdraw sucessfully", withdraw)
    def currentbalance(self):
        print("the current balance is",self.balance)


    print("Welcome to Indian bank cbe")
number=int(input("enter account num:"))
name=input("enter accountholder name")
address=input("enter accountholder address")
mobnum=int(input("enter accountholder mobile number"))
DOB=(input("enter accountholder DOB"))
obj=bank(number,name,address,mobnum,DOB)
while True:
    key=int(input("please select any option:"))
    if key==1:
        print("show_account")
        obj.show_account()
    elif key==2:
        print("Modify_Account")
        obj.show_account()
    elif key==3:
        obj.deposit()
    elif key==4:
        obj.withdraw()
    elif key==5:
        obj.currentbalance()
    elif key==6:
        break



