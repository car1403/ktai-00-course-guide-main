stds = [
    {"name": "John", "age": 30, "score": [90,80,70,80]},
    {"name": "John", "age": 40, "score": [91,81,71,81]},
    {"name": "John", "age": 50, "score": [93,83,73,83]},
]
total = 0
age_list = []
for std in stds:
    age = std["age"]
    age_list.append(age)
    total += age

print(total)
print(total/len(stds))
print(min(age_list))
print(max(age_list))



