from geopy.distance import geodesic

delhi = (28.7041, 77.1025)
mumbai = (19.0760, 72.8777)

distance = geodesic(delhi, mumbai).kilometers

print("Distance Details")
print( "-" * 30)
print(f"Delhi Coordinates: {delhi}")
print(f"Mumbai Coordinates: {mumbai}")
print(f"The distance between Delhi and Mumbai is approximately {distance:.2f} kilometers.")
