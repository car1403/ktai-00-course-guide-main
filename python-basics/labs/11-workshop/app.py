from db import insert, select_all, select_one, delete as remove, update as modify, search as search_name

def set_level(level:int):
    if level == 1:
        return "Gold"
    elif level == 2:
        return "Silver"
    else:
        return "Bronze"

# Menu 화면
def menu():
    print("고객관리 App")
    print("1. 고객등록")
    print("2. 고객전체조회")
    print("3. 고객조회")
    print("4. 고객삭제")
    print("5. 고객수정")
    print("6. 이름조회")

# 1. 고객등록 화면
def create():
    print("--------------------")
    print("고객등록 화면")
    id = input("Id 입력:")
    name = input("Name 입력:")
    age = int(input("Age 입력:"))
    level = int(input("Level 입력:"))
    cust = insert(id, name, age, level)
    if cust == None:
        print(f"{id} 고객이 이미 존재합니다.")
    else:
        print(f"{cust['name']}님 가입 완료")

# 2. 고객 전체조회 화면
def getall():
    print("--------------------")
    print("고객 전체조회 화면")
    # 2개가 나와야 한다( 고객리스트, 나이평균)
    result = select_all()

    print(result["avg"])
    for cust in result["custs"]:
        print(cust["id"], cust["name"], set_level(cust["level"]) )


# 3. 고객 한명 조회 화면
def get():
    print("--------------------")
    print("고객 한명 조회 화면")
    id = input("ID 입력:")
    cust = select_one(id)
    if cust == None:
        print("존재 하지 않습니다.")
    else:
        print(f"{cust['id']}\t{cust['name']}\t{ set_level(cust['level'])  }")

# 4. 고객 삭제 화면
def delete():
    print("--------------------")
    print("고객 삭제 화면")
    id = input("삭제 할 ID 입력:")
    cust = remove(id)
    if cust == None:
        print("삭제할 정보가 없습니다.")
    else:
        print(f"{cust['id']}님 삭제 했습니다.")

# 5. 고객 수정 화면
def update():
    print("--------------------")
    print("고객 수정 화면")
    id = input("수정할 Id 입력:")
    name = input("수정할 Name 입력:")
    age = input("수정할 Age 입력:")
    level = input("수정할 Level 입력:")
    cust = modify(id, name, age, level)
    if cust == None:
        print("수정정보 없습니다.")
    else:
        print(f"{cust['name']}님 정보가 수정 되었습니다.")

def search():
    print("--------------------")
    print("이름 검색 화면")
    name = input("수정할 Name 입력:")
    cust_list = search_name(name)
    if cust_list == None:
        print("고객을 찾을수 없습니다")
    else:
        for cust in cust_list:
            print(f"{cust['id']} {cust['name']}")

# Main 화면
def app():
    
    while(True):
        menu()
        cmd = input("Input Cmd:")
        if cmd == "q":
            print("Bye")
            break
        elif cmd == "1":
            create()
        elif cmd == "2":
            getall()
        elif cmd == "3":
            get()
        elif cmd == "4":
            delete()
        elif cmd == "5":
            update()
        elif cmd == "6":
            search()

if __name__=="__main__":
    print("start")
    app()
    print("end")