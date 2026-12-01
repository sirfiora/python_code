import math

print("1"+".."*10)
name = "John" #str 字串型態
score = 80 #int 整數型態
print(type(name))
print(type(score))
print(name + " score is " + str(score))

#,
print(name,score) #間格預設空白,結尾換行
print(name,score,sep="&",end=" ") #間格&,結尾空白
print("test")

#參數格式化:%
# %s ==>str
# %d ==>int
# %f ==>float 
# %c ==>char
print("2"+".."*10)
print("%s score is %d" %(name,score))
print("PI = %f"%(math.pi))
print("PI = %10.3f"%(math.pi)) #長度10，小數為3 [.]也算長度
print("PI = %6.0f"%(math.pi)) #長度6，小數為0
print("PI = %.3f"%(math.pi)) #小數為3

#參數格式化:format
print("3"+".."*10)
print("{} score is {}".format(name,score))
print("PI = {}".format(math.pi))
print("PI = {:10.3f}".format(math.pi)) #長度10，小數為3 [.]也算長度
print("PI = {:6.0f}".format(math.pi)) #長度6，小數為0
print("PI = {:.3f}".format(math.pi)) #小數為3

# f-string python3.6以後
print("4"+".."*10)
print(f"{name} score is {score}")
print(f"PI = {math.pi}")
print(f"PI = {math.pi:10.3f}") #長度10，小數為3 [.]也算長度
print(f"PI = {math.pi:6.0f}") #長度6，小數為0
print(f"PI = {math.pi:.3f}") #小數為3

###########
##########
