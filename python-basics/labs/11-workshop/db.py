cust_db = []

def insert(id:str, name:str, age:int, level:int):
    """ 사용자 정보를 입력 합니다. """
    cust = dict()
    cust["id"] = id
    cust["name"] = name
    cust["age"] = age
    cust["level"] = level
    cust_db.append(cust)
    print(f"{len(cust_db)}입력 완료")

def select_all():
    print()

def select_one():
    print()

def delete():
    print()

def update():
    print()