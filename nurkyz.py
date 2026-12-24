# age = int(input("Жазынызды киргизиниз"))
# bilet = int(input("Билетттин саны: "))
# student = input("Студентсизби? (ооба/жок == ооба):")


# if age <=0 or bilet <=0:
#     print("Туура эмес жаш же туура эмес сан")
# else:
#     if age <= 12:
#         baa = 100
#         print("Билеттин баасы 100 сом")
#     elif age <= 17:
#         baa = 150
#         print("Билеттин баасы 150 сом")
#     else:
#         baa = 250
#         print("Билеттин баасы 250 сом")

# Jalpy_baa = baa * bilet
# arzandatuu = 0

# if student == "ооба":
#     arzandatuu = baa * 0.20
# elif student == "Жок":
#     print("Сизге арзандатуу жок")


# if student == "ооба" or student == "жок":
#         print("Жалпы төлөм:", total, "сом")



# if bilet >= 5:
#     arzandatuu = baa * 0.10

# name = input("Окучунун аты-жонун киргизиниз: ")
# age = int(input("Жашынызды киргизиниз: "))
# score = int(input("Окучунун алган балын киргизиниз: "))

# with open("student.txt", "w", encoding="utf-8") as file:
#     file.write(f"Аты-жену: {name}\n")
#     file.write(f"Жашы: {age}\n")
#     file.write(f"Алган баллы: {score}\n")

# print ("\nМаалымат файлга ийгиликтуу сакталды!")



# with open("student.txt", "r", encoding="utf-8") as file:
#     content = file. read ()



# print("\n --- ОКУУЧУНУН МААЛЫМАТТАРЫ--. ")
# print(content)


# import random

# kokustuk_san = random.randint(1, 100)
# print(f"1ден 100гө чейинки кокустук сан: {kokustuk_san}")


# import math

# san = float(input("Сан киргизиңиз: "))

# if san >= 0:
# tamyr = math.sqrt(san)
# print(f"{san} санынын квадраттык тамыры: {tamyr}")
# else:
# print("Терс сандан чыныгы квадраттык тамыр чыкпайт!")

# import random

# # Компьютер 1ден 10го чейин бир сан тандайт
# qupuia_san = random.randint(1, 10)
# boljo = int(input("1ден 10го чейин бир сан тапкыла: "))

# if boljo == qupuia_san:
# print("Азаматсың! Туура таптың!")
# else:
# print(f"Таба албай калдың. Мен {qupuia_san} санын ойлогом.")


# import random

# kokustuk_san = random.randint(1,6)
# print(f"Түшкөн сан: {kokustuk_san}")


# import random

# kokustuk_san = random.randint(100,999)
# print(f"Сиздин лотерея номериниз: {kokustuk_san}")



# import math

# print(math.ceil(7.3))


# import math

# print(math.floor(7.3))



# import random

# igrok_upay = 0
# komputer_upay = 0


# import random

# upai1 = 0
# upai2 = 0

# while max(upai1, upai2) < 20:
#     san1 = random.randint(1, 6)
#     san2 = random.randint(1, 6)
#     print("1-ойунчу саны: ", san1)
#     print("2-ойунчу саны: ", san2)

# if san1 > san2:
#     upai1 += 1
#     print("1-ойунчу утту!")
# elif san2 > san1:
#     upai2 += 1
#     print("2-ойунчу утту!")
# else:
#     print("Тең ойнотушту!")

# print("жалпы упайлар: 1-ойунчу: ", upai1, " 2-ойунчу: ", upai2)
# print("-----------------------------")

# if upai1 >= 3:
#     print("1-ойунчу утту!")
#     break
# elif upai2 >= 3:
#     print("2-ойунчу утту!")
# break



# class Chicken:
#     eggs = 0

#     def sound(self):
#         print("Ку-ка-ре-ку / Кыт-кыт!")

#     def lay_egg(self):
#         self.eggs = self.eggs + 1
#         print("Жумуртка:", self.eggs)


# ch = Chicken()

# ch.sound()
# ch.lay_egg()
# ch.lay_egg()



# class product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def show_info(self):
#         print(self.name, self.price)

# product1 = product("Алма", 100)
# product2 = product("Апельсин", 140)

# product1.show_info()
# product2.show_info()