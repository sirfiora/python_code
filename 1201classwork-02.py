cm = float(input("請輸入身高（cm）："))
kg = float(input("請輸入體重（kg）："))
BMI = kg / (cm / 100) ** 2
print(f"BMI：{BMI:.2f}")
if(BMI>= 35):
    print("重度肥胖")
elif(BMI>= 27):
    print("中度肥胖")
elif(BMI>= 24):
    print("輕度肥胖")
elif(BMI>= 18.6):
    print("正常範圍")
else:
    print("體重過輕")