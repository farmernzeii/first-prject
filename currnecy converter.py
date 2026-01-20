amount = int(input("amount: "))
currency = (input("kes or usd: "))
if currency == "kes":
    convert = amount / 130
    print ("amount in usd is: " + str(convert))
else:
    convert = amount * 130
    print ("amount in kes is: " + str(convert))
