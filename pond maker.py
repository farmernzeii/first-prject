width = input("Please enter width: ")
length = input("Please enter length: ")
depth = input("Please enter depth: ")
area = int(width) * int(length)
volume = area * int(depth)
print("Cubic metres of water:", volume)
print("\n")
print("Filling up pond with water")
print("---------------")
second = input("Enter litres per second: ")
hour = int(second) * 3600
print("Litres per hour:", hour)
day = hour * 24 / 1000
print("Cubic metres per day:", day)

for i in range (12) :
    rainfall = input(" enter rainfall (in millilitres):")
    rainfall = float(rainfall) 

    evaporation = area * 75/1000
    rain = area * rainfall/1000
    change = rain - evaporation

    print("The change in volume is", change, )
    volume = volume + change
    print("The new volume is", volume)   
  
