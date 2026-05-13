from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay():
        pass

class GooglePay(Payment):
    def pay(self,money):
        print(f"{money} paid successfully via Googlepay")
class PhonePay(Payment):
    def pay(self,money):
        print(f"{money} paid successfully via Phonepay")




class customer:
    def __init__(self,name,phone_num):
        self.name=name
        self.phone_num=phone_num

class restaurant:
    def __init__(self,name,menu):
        self.name=name
        self.menu=menu
    def show_menu(self):
        print(self.menu)

class cart:
    def __init__(self,restaurant,customer):
        self.restaurant=restaurant
        self.customer=customer
        self.items=[]
    def add_items(self,newitem):
        self.items.append(newitem)
    def calculateitemcost(self):
        return sum([val for obj in self.items for val in obj.values()])
    
    def ordersummary(self):
        print(self.items)
        print(f"Total bill: ₹ {self.calculateitemcost()}" )

print("welcome to food court")
name=input("enter your name: ")
phone_num=input("enter your phone no: ")
customer=customer(name,phone_num)
print("1.kfc 2.bawarchi 3.paradise 4.creamstone 5.dominos")

selected_res=input("please choose above restaurant to continue your order: ")

match(selected_res):
    case "1":
        restaurant=restaurant("kfc",{"1.chickenwings":599,"2.chickenlegs":599,"3.chickenpopcorn":499,"4.nuggets":599})
        restaurant.show_menu()
        cart=cart(restaurant,customer)
        item=input("please choose item(1 or 2 or 3 or 4 or done to complete)")
        while(True):
            item=input("please choose item(1 or 2 or 3 or 4 or done to complete)")
            match(item):
                case "1":
                    cart.add_items({"chickenwings":599})
                case "2":
                    cart.add_items({"chickenlegs":599})
                case "3":
                    cart.add_items({"chickenpopcorn":499})
                case "4":
                    cart.add_items({"nuggets":599})
                case __:
                    print("please select valid items")
            if(item=="done"):
                break
        cart.ordersummary()
        amount=cart.calculateitemcost()
        payment_option=input("1.googlepay 2.phonepay")
        match(payment_option):
             case "1":
                payment=GooglePay()
                payment.pay(amount)
             case "2":
                payment=PhonePay()
                payment.pay(amount)

            
                                
    case "2":
        restaurant=restaurant("bawarchi",{"1.chickenbiryani":599,"2.chickenpulavu":599,"3.muttonbiryani":499,"4.mandi":899})
    case "3":
        restaurant=restaurant("paradise",{"1.chickenbiryani":599,"2.chickenpulavu":599,"3.muttonbiryani":499,"4.mandi":899})
    case "4":
        restaurant=restaurant("creamstone",{"1.choclate":599,"2.strawberry":599,"3.blachcurrent":499})
    case "5":
        restaurant=restaurant("dominos",{"1.largepizza":599,"2.mediumpizza":599,"3.burger":499,"4.chickenpuff":50})
    case __:
        print("please choose any one above the list")
