#宣告
#input 0 output 0
def test():
    print("=========XXX")
#input 1 output 1
def f1(x):
    return(x**2+x+1)
#input 2 output 1
def f2(x,y):
    return(x**2+y**2+1)  
#input 2 output 1
def f3(begin, end):
    total = 0
    for i in range(begin, end+1):
        total+=i
    return total
#input 2 output 4
def operation1(x,y):
    mul=x*y
    add=x+y
    minus = x-y
    div = x/y
    return[mul,add,minus,div]
#input 2 output 4
def operation2(x,y):
    mul = x*y
    add = x+y
    minus = x-y
    div = x/y
    return mul,add,minus,div
############################
#使用
test()

num1=f1(2)
print(f"num1={num1}")

num2=f2(2,3)
print(f"num2={num2}")

num3 = f3(1,5)
print(f"num3={num3}")

print("=============1==============")
list_num = operation1(2,3)
for value in list_num:
    print(value)
    
print("=============2==============")
num_mul,num_add,num_minus,num_div = operation2(2,3)
print(f"mul={num_mul}")
print(f"add={num_add}")
print(f"minus={num_minus}")
print(f"div={num_div}")