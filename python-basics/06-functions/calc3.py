from myfunc import factory_sum

# 입력 받은 숫자 만큼 1~ n까지의 합을 구하시오

num = int(input("input number"))

result = 0
result = factory_sum(num)
print(result)