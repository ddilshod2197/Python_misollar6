# 1-HISOB RAQAM VALIDATORI (Luhn algoritmi)
def luhn_check(raqam):
    raqamlar = [int(x) for x in raqam if x.isdigit()]
    summa = 0
    teskari = raqamlar[::-1]

    for i, r in enumerate(teskari):
        if i % 2 == 1:
            r *= 2
            if r > 9:
                r -= 9
        summa += r

    return summa % 10 == 0


karta = input("Karta raqamini kiriting: ")

if luhn_check(karta):
    print("Karta raqami YAROQLI ✅")
else:
    print("Karta raqami YAROQSIZ ❌")

# 2-TO‘RTBURCHAK CHIZISH (* bilan)
n = 5
m = 10

for i in range(n):
    print("*" * m)

# 3-SON SO‘ZLARDAN IFODA HISOBLAGICHI
sonlar = {
    "nol": 0, "bir": 1, "ikki": 2, "uch": 3, "to'rt": 4,
    "besh": 5, "olti": 6, "yetti": 7, "sakkiz": 8, "to'qqiz": 9
}

amallar = {
    "qo'shish": "+",
    "ayirish": "-",
    "ko'paytirish": "*",
    "bo'lish": "/"
}

matn = input("Ifodani kiriting: ").split()

ifoda = ""
for soz in matn:
    if soz in sonlar:
        ifoda += str(sonlar[soz])
    elif soz in amallar:
        ifoda += amallar[soz]

print("Hisoblanayotgan ifoda:", ifoda)
print("Natija:", eval(ifoda))

# 4-JSON BILAN ISHLASH (Talabalar)
import json

FAYL = "talabalar.json"

def yuklash():
    try:
        with open(FAYL, "r") as f:
            return json.load(f)
    except:
        return []

def saqlash(data):
    with open(FAYL, "w") as f:
        json.dump(data, f, indent=4)

def qoshish(ism, yosh):
    data = yuklash()
    data.append({"ism": ism, "yosh": yosh})
    saqlash(data)

def qidirish(ism):
    for t in yuklash():
        if t["ism"] == ism:
            return t
    return None

def ochirish(ism):
    data = [t for t in yuklash() if t["ism"] != ism]
    saqlash(data)

# Ishlatish
qoshish("Ali", 20)
print(qidirish("Ali"))
ochirish("Ali")

# 5-VAQT FARQI KALKULYATORI ⏰
from datetime import datetime

s1 = input("1-sana (YYYY-MM-DD HH:MM): ")
s2 = input("2-sana (YYYY-MM-DD HH:MM): ")

t1 = datetime.strptime(s1, "%Y-%m-%d %H:%M")
t2 = datetime.strptime(s2, "%Y-%m-%d %H:%M")

farq = abs(t2 - t1)

kun = farq.days
soat, qoldiq = divmod(farq.seconds, 3600)
daqiqa = qoldiq // 60

print(f"Farq: {kun} kun, {soat} soat, {daqiqa} daqiqa")


