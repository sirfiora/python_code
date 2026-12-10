try:
    num1 = int (input("請輸入第一個整數"))
    num2 = int (input("請輸入第二個整數"))
    r = num1 % num2
except KeyboardInterrupt:
    print("使用者中斷程式")
except ValueError:
    print("輸入發生非數值錯誤")
except Exception as e:
    print(f"發生{e}的錯誤")
else:
    print(f"ans  = {r}")
finally:
    print("一定會執行的錯誤")