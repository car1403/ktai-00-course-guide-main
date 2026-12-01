cust_db = [
    {"id":"id001","name":"이말숙","age":10,"level":1},
    {"id":"id002","name":"김말숙","age":20,"level":2},
    {"id":"id003","name":"장말숙","age":30,"level":3},
]

def insert(id:str, name:str, age:int, level:int):
    """ 사용자 정보를 입력 합니다. """
    print(type(age), type(level))
    for c in cust_db:
        if c["id"] == id:
            return None

    cust = dict()
    cust["id"] = id
    cust["name"] = name
    cust["age"] = age
    cust["level"] = level
    cust_db.append(cust)
    return cust


def select_all():
    """ 모든 고객정보를 리턴 """
    return cust_db

def select_one(id:str):
    """ 한명의 고객정보를 리턴 """
    for cust in cust_db:
        if cust["id"] == id:
            return cust

def delete():
    print()

def update(id:str, name:str, age:int, level:int):
    for cust in cust_db:
        if cust["id"] == id:
            cust["name"] = name
            cust["age"] = age
            cust["level"] = level
            return cust
            