
def cal(start, end):
    total = 0
    product = 1
    
    for i in range(start, end + 1):
        total += i
        product *= i
    return total, product

num_str = int(input("起始值:"))
num_end = int(input("終止值:"))
sum_val, prod_val = cal(num_str, num_end)

print(f"累加和為:{sum_val}，乘積值為:{prod_val}")
  

