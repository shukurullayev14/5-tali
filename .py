# 1.Private o‘zgaruvchi yaratish va unga bevosita murojaat qilishga harakat qilish.
# class Student:
#     def init(self, name, age,balance):
#         self.__name = name
#         self.__age = age
#         self.__balance=balance
#         self.__parol=1308
#     def get_info(self):
#         return f"Name: {self.__name}, Age: {self.__age}"
# st1=Student("Muhamad ali",13,5000)
# print(st1.get_info())
# # print(st1.__balance)
# 2.Getter va Setter metodlarini yozib, obyekt atributlariga to‘g‘ri ishlov berish.
# class Muhamadali:
#     def __init__(self, name, age,):
#         self.__name = name
#         self.__age = age

#     def get_age(self):
#         return self.__age
    
#     def set__age(self, new_age):
#         if new_age > 0:
#             self.__age = new_age
#         else:
#              print("Invalid number")
        
    
# st1=Muhamadali("Muhamad ali",13)
# print(st1.get_age())
# st1.set__age(-14)
# print(st1.get_age())
# 3.Protected atribut yaratib, uni voris klass ichida ishlatish.
# class Protected:
#     def __init__(self,name,age):
#         self._name=name
#         self._age=age
# class voris(Protected):
#     def get(self):
#         return f"ismi: {self._name}, yoshi: {self._age}"
# st1=voris("muhamad ali",13)
# print(st1.get())
# 4.Foydalanuvchi parolini faqat getter orqali olish va setter orqali o‘zgartirish.
class User:
    def init(self, username):
        self.username = username
        self.__password = None  
    def get_password(self):
        if self.__password is None:
            return "Parol ornatilmagan."
        else:
            return "69696969"  
    def set_password(self, new_password):
        if len(new_password) < 8:
            print("Paroli  8 ta qilin")
        else:
            self.__password = new_password
            print("Parol qoyildi")
    def check_password(self, password):
        if self.__password == password:
            print("Parol togri ")
        else:
            print("Parol notori ")
# 5.Maxfiy ma’lumotlarni (masalan, bank hisob raqami) saqlovchi klass yaratish va uning atributlariga to‘g‘ri ishlov berish.
