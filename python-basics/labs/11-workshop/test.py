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

print(cust_db)

# 전체조회 출력
# id, name, level
for cust in cust_db:
    print(f"{cust['id']},{cust['name']},{cust['level']}")