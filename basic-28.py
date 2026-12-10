file = open("data.txt") #open file
data = file.read()  #read
print(data)
file.close()  #colse

#####################
#with as - Automated file resource management 
with open("data.txt") as file2:
    data2 = file2.read()
    print(data2)

#####################
try: 
    with open("data2.txt") as file3:
        data3 = file3.read()
        print(data3)
except:
    print("fail to open")