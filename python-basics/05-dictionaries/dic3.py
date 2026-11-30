
stds = [
    {"name":"Jhon", "age":31},
    {"name":"Kim", "age":44},
    {"name":"Lee", "age":53},
]

print(type(stds))
print(len(stds))

# 학생들의 이름과 나이를 출력하시오
# 이름은: Jhon,  나이는: 30살
# 학생들의 나이의 평균을 구하시오
total_age = 0
for std in stds:
    print(f"이름 {std['name']} 나이 {std['age']}살")
    total_age += std['age']

print(f"학생들의 나이 평균: {total_age / len(stds) : .2f}살")


