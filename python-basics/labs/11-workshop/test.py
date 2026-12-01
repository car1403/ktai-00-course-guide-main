cust_db = []

cust = dict()
cust["id"] = "id001"
cust["name"] = "이말숙"
cust["age"] = 10
cust["level"] = 1 

cust_db.append(cust)

cust2 = dict()
cust2["id"] = "id002"
cust2["name"] = "김말숙"
cust2["age"] = 20
cust2["level"] = 2 
cust_db.append(cust2)

cust3 = dict()
cust3["id"] = "id003"
cust3["name"] = "김숙"
cust3["age"] = 40
cust3["level"] = 2 
cust_db.append(cust3)

print(cust_db)

# 전체조회 출력
# id, name, level
for cust in cust_db:
    print(f"{cust['id']}\t{cust['name']}\t{cust['level']}")

# ID가 id001 인 사용자 조회
for cust in cust_db:
    if cust["id"] == "id001":
        print(f"{cust['id']}\t{cust['name']}\t{cust['level']}")

# ID가 id002 인 사용자의 이름은 이말자로 변경 나이는 50 변경 
# 레벨은 3으로 변경
for cust in cust_db:
    if cust["id"] == "id002":
        cust["name"] = "이말자"
        cust["age"] = 50
        cust["level"] = 3

print(cust_db)


input_id = "id002"

for index, cus in enumerate(cust_db):
    if cus["id"] == input_id:
        cust_db.pop(index)
