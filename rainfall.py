width = input("Please enter width: ")
length = input("Please enter length: ")
depth = input("Please enter depth: ")
area = int(width) * int(length)
volume = area * int(depth)
print("Cubic metres of water:", volume)

for i in range (12) :
    rainfall = input(" enter rainfall (in millilitres):")
    rainfall = float(rainfall) 

    evaporation = area * 75/1000
    rain = area * rainfall/1000
    change = rain - evaporation

    print("The change in volume is", change, )
    volume = volume + change
    print("The new volume is", volume)

    if volume < 1600:
        print("WARNING")
        print("the water is below minimum")


       

