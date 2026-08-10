buying_price=(eval(input("Type in how much it costs to buy your product")))
selling_price=(eval(input("Input the selling price for your product")))

profit= selling_price-buying_price
if profit>0:
    print("The profit you have made is $",profit)
else:
    print("Your have made no profit")