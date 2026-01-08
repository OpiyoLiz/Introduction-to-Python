#defining a function of an online store where the user select an item to buy
def online_store():
    #prices of the three items
    item1_price = 350
    item2_price = 500
    item3_price = 800
    combo_1 = 90/100*(item1_price+item2_price)
    combo_2 = 90/100*(item1_price+item3_price)
    combo_3 = 90/100*(item2_price+item3_price)
    combo_4 = 75/100*(item1_price+item2_price+item3_price)
    
    print("Online Store")
    print("--------------------------------------------")
    print("product(S)".ljust(50),"Price")
    print("Item 1" . ljust(50), item1_price)
    print("Item 2". ljust(50), item2_price)
    print("Item 3". ljust(50), item3_price)
    print("Combo 1(Item 1 + Item 2)". ljust(50), combo_1)
    print("Combo 2(Item 1 + Item 3)". ljust(50), combo_2)
    print("Combo 3(Item 2 + Item 3)". ljust(50), combo_3)
    print("Combo 4(Item 1 + Item 2 + Item 3)". ljust(50), combo_4)
    print()
    print("_______________________________________________")
    print("For delivery Contact: +2547345672")

    
#Call the function
online_store()

    




