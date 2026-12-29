#1
scores=[]
nums=[45,88,92,60,75]

for num in nums:
    scores.append(num)

print(scores)

scores.remove(45)


print(scores)

print(max(scores))
print(min(scores))
print(sum(scores)/len(scores))

scores.sort()
print(scores)

passed_scores=[]

for i in scores:
    if i>=60:
        passed_scores.append(i)
       
print(passed_scores)  



#2


inventory = ["apple", "banana", "orange","apple", "kiwi", "apple"]
new_items=["mango","grape"]


print(inventory.count("apple"))
print(inventory.index("orange"))
inventory.extend(new_items)
print(inventory)

print(inventory[::-1])



#3
locations = [
  ("Tbilisi", 41.71, 44.82),
  ("Batumi", 41.64, 41.63),
  ("Kutaisi", 42.26, 42.71)
]

for city,longitude,latitude in locations:
    print(f'City: {city},Latitude: {latitude}, Longitude:{longitude}')
    

city_names =[city for city,latitude, longitude in locations]
    
print(city_names)    
    