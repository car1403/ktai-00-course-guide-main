# 이 프로그램은 1부터 5까지의 합계를 계산합니다.
# 평균을 출력 합니다.


total = 0  # 반복을 시작하기 전에 합계를 0으로 준비합니다.
count = 0  # 반복을 시작하기 전에 개수를 0으로 준비합니다.

for number in range(1, 11):  # 1, 2, 3, 4, 5를 하나씩 사용합니다.
    # TODO: 이번 수만 저장하지 않고 이전 합계에 이번 수를 더합니다.
    total = total + number
    # count = count + 1
    count +=  1

print("합계:", total)
print("평균:", total / count)  # 평균을 계산합니다.
