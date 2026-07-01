product=[
    ("smartphones","iphone16",70000,"apple"),
    ("smartphones","s25 ultra",120000,"samsung"),
    ("headphone","m16",1000,"rockerz"),
    ("watch","boatwave call3",1600,"boat"),
]

# show product
print(f"{'sr':<5}|{'category':<15}|{'name':<16}|{'price':<15}|{'brand'}")
print("-"*60)

for i ,(category,name,price,brand) in enumerate(product, start=1):
    print(f"{i:<5}|{category:<15}|{name:<16}|₹{price:<15}|{brand}")


cart={}

# loop
while True:
    choose=input("enter item sr no.or type 'na':")

    if choose =="na":
        break

    choose = int (choose)
    qty=int(input("enter quantity:"))

    products=product[choose-1]
    if products[1] in cart:
        cart[products[1]]+=qty

    else:
        cart[products[1]]=qty

# bill generator
def generate_bill(cart):
    total = 0
    print("\n__BILL___")

    for item_name, qty in cart.items():
        for category, name, price, brand in product:
            if name == item_name:
                amount = price * qty
                print(f"{name} * {qty} = ₹{amount}")
                total += amount

    print("---------")
    print("Total = ₹", total)

generate_bill(cart)



    
