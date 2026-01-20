print ("evaporating")
print ("------------")
length = float(input("Enter the length of the pond in metres: "))
width = float(input("Enter the width of the pond in metres: "))

area = length * width
evaporation = area * 75/1000
print ("The pond will lose", evaporation, "cubic metres of water per month.")
