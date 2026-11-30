from myfunction import factory_sum, get_customer

print("START")


while(True):
    cmd = input("Input command:(q, add, fac, get)")
    if cmd == "q":
        print("Bye")
        break
    elif cmd == "add":
        print("두개의 수를 입력받아 합을 구한다.")
        num1 = int(input("첫번째 수:"))
        num2 = int(input("두번째 수:"))
        total = num1 + num2 
        print(total)
    elif cmd == "fac":
        print("숫자 한개를 입력 합니다.")
        num = int(input("숫자 한개 입력:"))
        total = factory_sum(num)
        print(f"결과는 : {total}")
    elif cmd == "get":
        print("고객 번호를 입력 하세요")
        num = input("고객번호 입력 6자리:")
        result = None
        result = get_customer(num)

        print(result)
print("END")