# Constants
FUEL_PRICE = 55.5  # price of 1 litre of fuel, UAH
CONSUMPTION_PER_100KM = 8.2  # fuel consumption, litres per 100 km

distance = float(input("Please, type distance in km: "))
fuel_used = distance / 100 * CONSUMPTION_PER_100KM
trip_cost = fuel_used * FUEL_PRICE

# Full tens of kilometres and the kilometres left over
full_tens = int(distance // 10)
remaining_km = distance % 10

# Output
print(f"Distance: {distance:.2f} km")
print(f"Fuel used: {fuel_used:.2f} l")
print(f"Trip cost: {trip_cost:.2f} UAH")
print(f"Full tens of km: {full_tens}")
print(f"Remaining km: {remaining_km:.2f} km")
