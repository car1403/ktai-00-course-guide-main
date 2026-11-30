from myfunction import factory_sum, get_customer, getall_customer

print("START")


while(True):
    cmd = input("Input command:(q, add, fac, get, all)")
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
        print(f"아이디:{result['cust_id']}   이름:{result['name']} ")
    elif cmd == "all":
        print("모든 고개정보 조회")
        result = getall_customer()
        total = 0
        print(f"아이디\t\t이름")
        for cust in result:
            total += cust["age"]
            print(f"{cust["cust_id"]}\t\t{cust["name"]}")

        # 고객 나이 평균을 출력 하시오 
        print(total)
        print(total/len(result))
        

print("END")