def factory_sum(num):
    total = 0
    for data in range(1, num+1):
        total += data
    return total

def get_customer(cust_number):
    custs = [
        {"cust_id":"100100", "name":"이말숙", "age":20},
        {"cust_id":"100200", "name":"김말숙", "age":30},
        {"cust_id":"100300", "name":"정말숙", "age":40},
    ]
    for cust in custs:
        if cust_number == cust["cust_id"]:
            return cust
# 리스트 []
def getall_customer():
    custs = [
        {"cust_id":"100100", "name":"이말숙", "age":20},
        {"cust_id":"100200", "name":"김말숙", "age":30},
        {"cust_id":"100300", "name":"정말숙", "age":40},
        {"cust_id":"100400", "name":"이말숙", "age":50},
        {"cust_id":"100500", "name":"김말숙", "age":60},
        {"cust_id":"100600", "name":"정말숙", "age":70},
    ]
    return custs