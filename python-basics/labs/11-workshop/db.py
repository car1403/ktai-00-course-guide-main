cust_db = [
    {"id":"id001","name":"이말숙","age":10,"level":1},
    {"id":"id002","name":"김말숙","age":20,"level":2},
    {"id":"id003","name":"장말숙","age":30,"level":3},
    {"id":"id004","name":"장말숙","age":40,"level":1},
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
    result = dict()
    result["avg"] = 40
    result["custs"] = cust_db
    
    return result 

def select_one(id:str):
    """ 한명의 고객정보를 리턴 """
    for cust in cust_db:
        if cust["id"] == id:
            return cust

def delete(id:str):
    # 삭제 하고자 하는 id 가 없는지를 먼저 검사
    for cust in cust_db:
        if cust["id"] == id:
            break
        else:
            return None

    # 해당 id를 삭제
    for index, cust in enumerate(cust_db):
        if cust["id"] == id:
            cust_db.pop(index)
            return cust


def update(id:str, name:str, age:int, level:int):
    for cust in cust_db:
        if cust["id"] == id:
            cust["name"] = name
            cust["age"] = age
            cust["level"] = level
            return cust


def search(name:str):
    cust_list = list()

    for cust in cust_db:
        if cust["name"] == name:
            cust_list.append(cust)

    if len(cust_list) == 0:
        return None
    else:
        return cust_list