import random
import math

# 1
num = random.randint(1, 20)
print(f"18-masala: {num} → {'3 ga bo‘linadi' if num % 3 == 0 else '3 ga bo‘linmaydi'}")

# 2
lst = ["olma", "banan", "shaftoli", "gilos", "anor"]
tanlangan = random.choice(lst)
lst.remove(tanlangan)
print("19-masala: tanlangan =", tanlangan, ", yangilangan ro‘yxat =", lst)

# 3
num2 = random.randint(1, 1000)
print("20-masala:", num2, "ning kvadrati =", num2 ** 2)

# 4
parol = "".join(str(random.randint(0, 9)) for _ in range(6))
print("21-masala (6 xonali parol):", parol)

# 5
num3 = random.randint(1, 10)
print("22-masala:", num3, "ning faktoriali =", math.factorial(num3))

#6 
satr = "python dasturlash"
harf = random.choice(satr.replace(" ", ""))  
print("23-masala: tanlangan harf =", harf)

# 7
num4 = random.randint(0, 50)
print(f"24-masala: {num4} → {'7 ga bo‘linadi' if num4 % 7 == 0 else '7 ga bo‘linmaydi'}")

# 8
num5 = random.randint(1, 4)

if num5 == 1:
    xabar = "Bir tanlandi!"
elif num5 == 2:
    xabar = "Ikki tanlandi!"
elif num5 == 3:
    xabar = "Uch tanlandi!"
else:
    xabar = "To‘rt tanlandi!"

print("25-masala:", num5, "→", xabar)
