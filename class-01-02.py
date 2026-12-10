class Student():
    def __init__(self): #建構方法(Constructor),通常作用為初始化        
        self.sno = ""  #屬性 (Attribute)
        self.sneme=""   #屬性 (Attribute)
    def iam(self):       #方法(Method)
        print(f"I am {self.sno} : {self.sneme} 3Q")

s1 =Student()
s1.sno='1001'
s1.sneme='John'
s1.iam()

s2 =Student()
s2.sno='1002'
s2.sneme='Mary'
s2.iam()