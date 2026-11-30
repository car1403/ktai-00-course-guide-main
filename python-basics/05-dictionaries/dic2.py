std = {"name": "John", "age": 30, "score": [90,80,70,80]}

name = std["name"]
age = std["age"]
score = std["score"]

# 학생 점수 평균을 구하시오 
avg = sum(score) / len(score)
print(avg)

# 학생 점수에서 1번째와 3번째 점수의 합과 평균을 구하시오 
first_and_third_sum = score[0] + score[2]
first_and_third_avg = first_and_third_sum / 2
print(first_and_third_sum)
