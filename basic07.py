#建立
print("...................1...................")
dict1 = {'name': 'Alice', 'age': 25, 'city': 'New York'}
print(dict1)
#再新增
dict1['one'] = "this is one"
print(dict1)
print("...................2...................")

dict2 ={}
dict2['one'] = 'one'
dict2[2] = 'two'
print(dict2)
print("...................3...................")
#取值
print(dict1['age'])
print(dict1['one'])
print(dict1.get('sample'))#不存在的key會回傳None
print(dict1.get('sample', 'Key not found'))#不存在的key會回傳指定的訊息
print(dict1.get('name'))

print("...................4...................")
#修改
print(dict1)
dict1['name'] = 'Bob'
print(dict1)
print("...................5...................")
#刪除
del dict1['name'] 
print(dict1)
print("...................6...................")
#取KEY,藉由KEY產生VALUE
for key in dict1:
    print(f"{key}->{dict1[key]}")
print("...................7...................")
#items() 會回傳一個包含所有鍵值對的列表，每個鍵值對都是一個元組
for item in dict1.items():
    print(item,end="\n")
    print(f"{item[0]}->{item[1]}",end="\n\n")
print("...................8...................")
#items() 會回傳一個包含所有鍵值對的列表，每個鍵值對都是一個元組
for key, value in dict1.items():
    print(f"{key}->{value}")    