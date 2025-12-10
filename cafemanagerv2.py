#I used the powerpoints and example code from class to help me write my redone code,  
#the only internet help i used was for the loadcart function and txt file, i used the python.org website

taxRate = 0.095
dataFile = "cafeManager.txt"
itemNames = []
itemPrices = []
itemQuantities = []
def loadCart():
    try:
        f = open(dataFile, "r")
        for line in f:
            parts = line.split(",")
            name = parts[0]
            price = float(parts[1])
            qty = int(parts[2])
            itemNames.append(name)
            itemPrices.append(price)
            itemQuantities.append(qty)
        f.close()
    except FileNotFoundError:
        pass 

def saveCart():
    f = open(dataFile, "w")
    for i in range(len(itemNames)):
        name = itemNames[i]
        price = itemPrices[i]
        qty = itemQuantities[i]
        f.write(name + "," + str(price)+ "," + str(qty) + "")
    f.close()

def showBanner():
    print("=====================")
    print(" welcome to Garretts ")
    print("=====================")
    print("tax rate", taxRate * 100, "%")
def viewCart():
    if len(itemNames) == 0:
        print("cart is empty")
        return 
    print("--cart--")
    subtotal = 0
    for i in range(len(itemNames)):
        name = itemNames[i]
        price = itemPrices[i]
        qty = itemQuantities[i]
        lineTotal = price * qty
        subtotal += lineTotal
        print(str(i + 1) + "," + name+ "-$" + str(price) + "x" + str(qty) + " =$" + str(lineTotal))
    print("subtotal: $" + str(round(subtotal, 2)))
def checkout():
    if len(itemNames) == 0:
        print("cart is empty")
        return
    subtotal = 0 
    for i in range(len(itemNames)):
        subtotal += itemPrices[i] * itemQuantities[i]
    code = input("enter discout code (press enter to skip):")
    discount = 0 
    if code.upper() == "student10":
        discount = subtotal * 0.10
        print("discount applied")
    subtotalAfterDiscount = subtotal - discount
    taxAmount = subtotalAfterDiscount * taxRate
    total = subtotalAfterDiscount + taxAmount
    print("cehckout summary")
    print("subtotal: $" + str(round(subtotal, 2)))
    print("discount: $" + str(round(discount, 2)))
    print("tax: $" + str(round(taxAmount, 2)))
    print("total: $" + str(round(total, 2)))

def main():
    loadCart()
    showBanner()
    while True:
        print("menu options")
        print("1. add item")
        print("2. view cart")
        print("3. remove item")
        print("4. checkout")
        print("5. quit")
        choice = input("enter choice (1-5):")
        if choice == "1":
            name = input("enter item name")
            try:
                price = float(input("enter price"))
                qty = int(input("enter quantity"))
            except:
                print("please enter a number")
                continue
            if price > 0 and qty > 0:
                itemNames.append(name)
                itemPrices.append(price)
                itemQuantities.append(qty)
                saveCart()
                print("item added")
            else:
                print("price and quantity must be positive")
        elif choice == "2":
            viewCart()
        elif choice == "3":
            viewCart()
            if len(itemNames) > 0:
                try:
                    number = int(input("enter item number ot remove"))
                    index = number - 1
                    if 0 <= index < len(itemNames):
                        itemNames.pop(index)
                        itemPrices.pop(index)
                        itemQuantities.pop(index)
                        saveCart()
                        print("item removed")
                    else:
                        print("invalid item number")
                except:
                    print("please enter a number")
        elif choice == "4":
            checkout()
        elif choice == "5":
            print("thanks for coming")
        else:
            print("invalid choice")
main()

