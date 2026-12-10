def tmp(c):
    f=c*1.8+32
    return f

c = float(input("請輸入攝氏溫度:"))
f=tmp(c)
print(f"華氏溫度為:{f:.1f}度")