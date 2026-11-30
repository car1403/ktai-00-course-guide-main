print("START")


while(True):
    cmd = input("Input command:(q, add, fac)")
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
        total = 0
        for data in range[1: num+1]:
            total += data
        print(total)

print("END")