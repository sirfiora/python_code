#可變長度位置參數
def buy(*price):
    print(price)


######################
print("=========1=========")
buy(1,2,3,4)     #形成tuple格式

data=("bill",1,"tt")
print("=========2=========")
buy(*data)     #若格式為tuple，保持維度
print("=========3=========")
buy(data)       #多加一層tuple

list_data = ['bill',1,'tt']
print("=========4=========")
buy(*list_data)     
print("=========5=========")
buy(list_data) 