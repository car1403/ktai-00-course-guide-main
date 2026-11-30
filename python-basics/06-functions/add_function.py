from myfunc import add_numbers

# 함수를 정의하는 것만으로 실행되지는 않습니다. 괄호 안에 값을 넣어 호출합니다.
result = add_numbers(3, 5)
print("합계:", result)
# 같은 기능에 다른 숫자를 전달해 다시 사용할 수 있습니다.
print("다른 합계:", add_numbers(10, 20))
