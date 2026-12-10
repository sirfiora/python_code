#類別 =藍圖 =紅豆餅模子
#物件 = 房子 =車子 =紅豆餅
class MyClass():
    def __init__(self): #建構方法(Constructor),通常作用為初始化        
        self.text = 'ABC'  #屬性 (Attribute)容器
    def clear(self):       #方法(Method)
        self.text=""

 #建構方法:在物件建立時會執行一次
A = MyClass() #由類別建立物件() (Instantiate an object from a class)
print(f"text={A.text}")  #物件.屬性將值取出
#修改
A.text = "DEF"
print(f"text={A.text}")
#使用方法
A.clear()
print(f"text={A.text}")