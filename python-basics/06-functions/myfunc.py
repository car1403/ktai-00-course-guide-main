def divide(num1, num2):
    result = 0
    if num2 != 0:
        result = num1 / num2
    else:
        result = "분모가 0이 아니어야 합니다."
    return result

# 특정 숫자가 들어오면 1 ~ num 까지의 합을 구해서 
# return 합니다.
def factory_sum(num):
    result = 0
    for data in range(1, num+1):
        result += data
    return result

# def는 다시 사용할 기능에 이름을 붙입니다. 아래 두 값은 함수를 부를 때 전달받습니다.
def add_numbers(first, second):
    # return은 계산한 값을 함수를 부른 곳으로 돌려줍니다. 화면 출력과는 다릅니다.
    return first + second

# 이미 배운 두 점수의 평균 계산을 함수로 묶습니다.
def average_two(first, second):
    return (first + second) / 2  # 괄호 안 덧셈을 먼저 하고 2로 나눕니다.
