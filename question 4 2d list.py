def total_price(purchases):
    sum_ = 0

    for i in range (0,10):
        sum_ = sum_ + purchases[i][2]
    return sum_
    
def total_decorating_price(purchases):
    decor_sum = 0

    for i in range (0,10):
        if purchases[i][1] == "Decorating":
            decor_sum = decor_sum + purchases[i][2]
    return decor_sum
            

def main():
    purchases= [["Matt Pink Paint", "Decorating", 6.99],
                ["Floral Wallpaper", "Decorating", 7.99],
                ["Magnolia Gloss Paint", "Decorating", 5.49],
                ["Weed Killer", "Gardening", 2.99],
                ["Picture Frame", "Decorating", 8.99],
                ["Plug Socket", "Electrics", 6.99],
                ["Doorbell", "Electrics", 15.99],
                ["Matt White Paint", "Decorating", 4.99],
                ["Tiles", "Decorating", 19.99],
                ["Grass Seed", "Gardening", 1.99],
                ["Lawn Mower", "Gardening", 129.99]
                ]
    total_decor = print(f"Total Price of decorating items is {total_decorating_price(purchases)}")
    overall_total = print(f"Total Price of all items is {total_price(purchases)}")
    dicount = ()
                        

if (__name__ =="__main__"):
    main()

