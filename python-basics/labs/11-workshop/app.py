from db import insert

# Menu 화면
def menu():
    print("고객관리 App")
    print("1. 고객등록")
    print("2. 고객전체조회")
    print("3. 고객조회")
    print("4. 고객삭제")
    print("5. 고객수정")

# 1. 고객등록 화면
def create():
    print("--------------------")
    print("고객등록 화면")
    id = input("Id 입력:")
    name = input("Name 입력:")
    age = input("Age 입력:")
    level = input("Level 입력:")
    insert(id, name, age, level)

# 2. 고객 전체조회 화면
def getall():
    print("--------------------")
    print("고객 전체조회 화면")

# 3. 고객 조회 화면
def get():
    print("--------------------")
    print("고객 조회 화면")

# 4. 고객 삭제 화면
def delete():
    print("--------------------")
    print("고객 삭제 화면")

# 5. 고객 수정 화면
def update():
    print("--------------------")
    print("고객 수정 화면")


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

if __name__=="__main__":
    print("start")
    app()
    print("end")