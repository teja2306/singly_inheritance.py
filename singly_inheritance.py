class Customer:
    def __init__(self,name,pnumber,address):
        self.name=name
        self.pnumber=pnumber
        self.address=address
    def order(self):
        print("i am ordering food")
    def cancel(self):
        print("i am canceling food")
    def payment(self):
        print("iam paying order")
class GoldCustomer(Customer):
    def __init__(self,name,pnumber,address,goldId):
        super().__init__(name,pnumber,address)
        self.goldId=goldId
    def free_delivery(self):
        print(" i am ordering with free cost")
c=Customer("Alice",978654321,"Hyd")
g=GoldCustomer("Bob",1234567890,"Banglore",123)

print(g.name)
print(g.pnumber)
print(g.address)
print(g.goldId)
g.order()
g.cancel()
g.payment()
    
