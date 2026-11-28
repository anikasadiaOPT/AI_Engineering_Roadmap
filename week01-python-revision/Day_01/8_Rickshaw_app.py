#Build the fare logic for a rickshaw app.

#Up to 2 km costs 40.
#2 to 5 km costs 40 plus 15 per km beyond 2.
#Over 5 km costs the 5 km fare plus 12 per km beyond 5.
#A night ride (after 10 PM) adds 20%.

#Test with 1, 2, 5 and 7 km. 7 km by day must print 109, and 7 km at night must print 130.8.


km = float(input("Enter the distance in km: "))
night_ride = input("Is it a night ride? (y/n): ").lower() == 'y'

fare = 40
if(km<= 2 and km>0):
    fare = 40
    
elif(km>2 and km <=5):
    fare = 40 + (km - 2) * 15

elif(km>5):
    fare = 40 + (5-2) * 15 + (km-5) * 12
else: 
    print("Invalid distance entered.") 

if(night_ride):
    fare = fare * (1 + 0.2)

print(f"The fare for your ride is: {round(fare,2)}")