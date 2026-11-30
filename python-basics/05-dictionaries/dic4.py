stds = [
    {"name": "John", "age": 30, "score": [90,80,70,80]},
    {"name": "John", "age": 40, "score": [91,81,71,81]},
    {"name": "John", "age": 50, "score": [93,83,73,83]},
    {"name": "John", "age": 30, "score": [90,80,70,80]},
    {"name": "John", "age": 40, "score": [91,81,71,81]},
    {"name": "John", "age": 50, "score": [93,83,73,83]},
]
total = 0
age_list = []
std_total = 0
count = 0
for std in stds:
    # 모든 학생들의 모든 과목의 합 구하기
    count += len(std["score"])
    # 나이의 최대 최소를 구하기 위한 코드 
    age = std["age"]
    age_list.append(age)
    # 나이의 합을 구하고 평균을 구하기 위한 코드
    total += age
    score_list = std["score"]
    score_total = sum(score_list)
    std_total += score_total
    print(f"{std['name']} 합계:{score_total}")

print(std_total)
print(std_total/count)

# print(total)
# print(total/len(stds))
# print(min(age_list))
# print(max(age_list))



