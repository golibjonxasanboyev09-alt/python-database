# class Shifokor:
#     def __init__(self ,ismi ,yoshi ,mutaxassisligi):
#         self.ism = ismi
#         self.yoshi = yoshi
#         self.mutaxassisligi = mutaxassisligi

#     def malumot_ber(self):
#         return f"Shifokor ismi: {self.ism}\nShifokor yoshi: {self.yoshi}\nShifokor mutaxassisligi:{self.mutaxassisligi}"

# doktor1 = Shifokor("Ali",40,"Bolalar shifokori")
# doktor2 = Shifokor("Xasan",38,"Jaroh")
# print(doktor1.malumot_ber(),doktor2.malumot_ber())
# 1
# class Student:
#     def __init__(self, ismi , yoshi , bahosi):
#         self.ism = ismi
#         self.yoshi = yoshi
#         self.baho = bahosi
#     def malumot_ber(self):
#         return f"Stodent ismi: {self.ism}\nStodent yoshi: {self.yoshi}\nStodent bahosi:{self.baho}"

# student1 = Student("Ali",19,("100/87,Bu 4 baho"))
# student2 = Student("Xasan",19,("100/83,Bu 4 baho"))
# student3 = Student("Xusan",19,("100/75,Bu 3 baho"))
# print(student1.malumot_ber(),student2.malumot_ber(),student3.malumot_ber())
# 2
# class Avto:
#     def __init__(self, madel, yil ,rang):
#         self.madel = madel
#         self.yil = yil
#         self.rang = rang
#     def malumor_ber(self):
        
#         return f"Avto madel: {self.madel}\nAvto yil: {self.yil}\nAvto rang: {self.rang}"
# avto1 = Avto("BMW",2018,("kok"))
# avto2 = Avto("cevralet",2016,("qora"))
# avto3 = Avto("ww124",2022,("qizil"))

# print(avto1.malumor_ber(),avto2.malumor_ber(),avto3.malumor_ber())

# 4
# class Dokon:
#     def __init__(self , maxsulot):
#         self.maxsulot = maxsulot 
#         self.royhat = []
#     def add_meva(self,maxsulot_nomi):
#         self.royhat.append(maxsulot_nomi)
#     def show_meva(self):
#         return f"{self.maxsulot} dokon maxsulotlar royxati {self.royhat}"

# dokon = Dokon("Magnit")
# dokon.add_meva("Limon")
# dokon.add_meva("Banan")
# dokon2 = Dokon("Xalimaxon")
# dokon2.add_meva("uzum")
# dokon2.add_meva("olma")

# print(dokon.show_meva())
# print(dokon2.show_meva())
# 5
# class ishchi:
#     def __init__(self , kampaniya_nomi):
#         self.kampaniya = kampaniya_nomi 
#         self.royhat = []
#     def add_ishchi(self,kampaniya_nomi):
#         self.royhat.append(kampaniya_nomi)
#     def show_ishchi(self):
#         return f"{self.kampaniya_nomi} kampaniya ishchilari {self.royhat}"

# ishchi = ishchi("shivaki")
# ishchi.add_ishchi("ixlos")
# ishchi.add_ishchi("abdumajid")


# print(ishchi.show_ishchi())
# 6
# class Mashina:
#     def __init__(self,madel):
#         self.madel = madel
#         self.tezlik = []

#     def add_tez(self , mashi_tezlik):

#         self.tezlik.append(mashi_tezlik)

#         return f"{self.madel} yangi madelaryaratish {self.tezlik}"
    
# mashin1 = Mashina("Kia K5")
# print(mashin1.add_tez("100"))
# 7
# class Telefon:
#     def __init__(self ,brend ,batareya ):
#         self.brend = brend
#         self.batareya = batareya

#     def malumot_ber(self):
#         return f"telefon brendi: {self.brend}\ntelefon batareya: {self.batareya}"

# telefon1 = Telefon("ayfon",12)
# telefon2 = Telefon("samsung",12)
# print(telefon1.malumot_ber(),telefon2.malumot_ber())
# 8
# class Oquvchi:
#     def __init__(self, ism , fan , tajriba):
#         self.ism = ism
#         self.fan = fan
#         self.tajriba = tajriba
#     def malumot_ber(self):

#         return f"oquvchi ism: {self.ism}\noquvchi fan : {self.fan}\noquvchi tajriba : {self.tajriba}"

# oquvchi1 = Oquvchi("ali","tarix","ortacha")
# oquvchi2 = Oquvchi("vali","fizika","oliy")
# oquvchi3 = Oquvchi("xasan","biyalogiya","mutaxasis")

# print(oquvchi1.malumot_ber(),oquvchi2.malumot_ber(),oquvchi3.malumot_ber(),)
# 9
# class Kompyuter:
#     def __init__(self , name , ram ,hdd , cpy ):
#         self.name = name
#         self.ram = ram
#         self.hdd = hdd
#         self.cpy = cpy

#         def info(self):
#             return f"name:{self.name}\n RAM:{self.ram}\n HDD:{self.hdd}\n CPY:{self.cpy}"
# kompyuter = Kompyuter("HP","16GB","1TB","IntelCore i5-10400f")
# print(kompyuter.info())
# 10
# class Sinif:
#     def __init__(self , royxat , oquvchi_qoshish):
#         self.royxat = royxat
#         self.oquvchi_qoshish = oquvchi_qoshish

#         def  info(self):
#             return f"royxat:{self.royxat}\n oquvchi_qoshish{self.oquvchi_qoshish}"
# sinif1 = Sinif("Ali")
# sinif2 = Sinif("Vali")
# sinif3 = Sinif("Xasan")
# sinif4 = Sinif("Oquvchi qoshi ")
# print(sinif1.info() , sinif2.info() , sinif3.info())
# 11
# class Shaxs:
#     def __init__(self , ism , familya , yosh):
#         self.ism = ism
#         self.familya = familya
#         self.yosh = yosh

#     def info(self):
#         return f"ism:{self.ism}\n familya:{self.familya}\n yosh:{self.yosh}"
# shaxs1 = Shaxs("ali","xusinov","17")
# shaxs2 = Shaxs("Vali","xasanov","15")
# print(shaxs1.info() , shaxs2.info())
# 12
# class Maktab:
#     def __init__(self,maktab_nomi):
#         self.maktab_nomi = maktab_nomi
#         self.sinflar = []


#     def add_class(self,klas_nomi):
#         self.sinflar.append(klas_nomi)
    
#     def show_class(self):
#         print(f"{self.maktab_nomi}dagi sinflar ro'yhati:\n ")
#         for i in self.sinflar:
#             print(i)



# maktab = Maktab("2-maktab")
# maktab.add_class("8-B Sinf")
# maktab.add_class("8-A Sinf")
# maktab.show_class()
# maktab2 = Maktab("3-maktab")
# maktab2.add_class("4-B sinf")
# maktab2.add_class("10-A sinf")
# maktab2.show_class()
# 13
# class Kitob:
#     def __init__(self, nom , mualim , saxifa):
#         self.nom = nom
#         self.mualim = mualim
#         self.saxifa = saxifa
#     def info(self):

#         return f"kitob nomi: {self.nom}\nkitob mualim : {self.mualim}\nkitob saxifa : {self.saxifa}\n"

# kitob1 = Kitob("layloni uyi","zulfi livaneli","300")
# kitob2 = Kitob("yashamoq","Abdula oripov","180")
# kitob3 = Kitob("xamsa","Alisher navoiy","250")
# print(kitob1.info(),kitob2.info(),kitob3.info(),)
# 14
# class kitobxona:
#     def __init__(self,obyekt):
#         self.obyekt = obyekt
#         self.kitoblar = []


#     def add_class(self,klas_nomi):
#         self.kitoblar.append(klas_nomi)
    
#     def show_class(self):
#         print(f"{self.obyekt}dagi kitoblar ro'yhati:\n ")
#         for i in self.kitoblar:
#             print(i)



# kitob = kitobxona("Yashamoq")
# kitob.add_class("Yashamoq")
# kitob.add_class("Yashamoq")
# kitob.show_class()
# maktab2 = kitob("Yashamoq")
# maktab2.add_class("Yashamoq")
# maktab2.add_class("Yashamoq")
# maktab2.show_class()
# 16
# class Hayvon:
#     def __init__(self , ism , turi , avozi):
#         self.ism = ism
#         self.turi = turi
#         self.avozi = avozi
#     def info(self):

#         return f"hayvon ism:{self.ism}\n hayvon turi :{self.turi}\n hayvon avozi : {self.avozi}\n"
# hayvon1 = Hayvon("sher", "yavoyi" , "aarrrrrr")
# hayvon2 = Hayvon("maymun", "yavoyi" , "uuuu u uu ")
# hayvon3 = Hayvon("it", "uy xayvoni" , "voov voov")

# print(hayvon1.info(),hayvon2.info(),hayvon3.info(),)
# 17
# class Uy:
#     def __init__(self, manzil , xonalar_soni):
#         self.manzil = manzil
#         self.xonalar_soni = xonalar_soni

#     def info(self):

#         return f"Uy manzil : {self.manzil}\nUydagi xonalar soni : {self.xonalar}"
    
# uy = Uy("xorazim" , "Topraqala" ,5)
# print(uy.info())
# 18
# class Oyla:
#     def __init__(self , ism , yosh , qiziqihs):
#         self.ism = ism
#         self.yosh = yosh
#         self.qiziqish = qiziqihs

#     def info(self):
#         return f"isim kiriting : {self.ism}\nyosh kiriting : {self.yosh}\nqiziqishingizni yozing : {self.qiziqish}\n"

# oyla = Oyla("ali" , "17" , "Aytishnik")
# print(oyla.info())
# 19
# class Sport:
#     def __init__(self , ism , sport_turi , natija):
#         self.ism = ism
#         self.sport_turi = sport_turi
#         self.natija = natija

#     def info(self):
#         return f"isim kiriting : {self.ism}\nsport_turi kiriting : {self.sport_turi}\nnatija yozing : {self.natija}\n"

# sport = Sport("ali" , "boks" , "100/65")
# print(sport.info())
# 21
# class Kampaniya:
#     def __init__(self, kampaniya_nomi):
#         self.kampaniya_nomi = kampaniya_nomi
#         self.ishchilar = []

#     def add_ishchi(self, ishchi_nomi):
#         self.ishchilar.append(ishchi_nomi)

#     def show_ishchilar(self):
#         print(f"{self.kampaniya_nomi} dagi ishchilar ro'yxati:")
#         for i in self.ishchilar:
#             print(i)


# # 1-kampaniya
# # kampaniya1 = Kampaniya("1-kampaniya")
# # kampaniya1.add_ishchi("Ali")
# # kampaniya1.add_ishchi("Vali")
# # kampaniya1.show_ishchilar()

# # print()

# # # 4-kampaniya
# # kampaniya2 = Kampaniya("4-kampaniya")
# # kampaniya2.add_ishchi("Xasan")
# # kampaniya2.add_ishchi("Xusan")
# # kampaniya2.show_ishchilar()
# 22
# class Kino:
#     def __init__(self , nom , janr):
#         self.nom = nom
#         self.janr = janr

#     def info(self):
#         return f"kinonomi : {self.nom}\nkino janr :{self.janr}\n"
    
# kino = Kino("oliklar" , 'qorqinchli')

# print(kino.info())
# 23
# class Kino:
#     def __init__(self , kun , soat , nom):
#         self.kun = kun
#         self.soat = soat
#         self.nom = nom

#     def info(self):
#         return f"kino kuni: {self.kun}\nkino soat:{self.soat}\nkino nomi:{self.nom}\n"
# kino = Kino("17" , "18:00" , "shum bola")
# print(kino.info())
# 24
# class Oqtuvchi:
#     def __init__(self, ism, familiya, fan):
#         self.ism = ism
#         self.familiya = familiya
#         self.fan = fan

#     def malumot(self):
#         return f"O‘qituvchi: {self.ism} {self.familiya}, Fani: {self.fan}"
# oqtuvchi = Oqtuvchi("ali" , "xusinov" , "kino")
# print(oqtuvchi.malumot())
# 25
# class Fakultet:
#     def __init__(self, nomi, dekan, talabalar_soni):
#         self.nomi = nomi
#         self.dekan = dekan
#         self.talabalar_soni = talabalar_soni

#     def malumot(self):
#         return f"Fakultet: {self.nomi}, Dekan: {self.dekan}, Talabalar soni: {self.talabalar_soni}"
# fukultet = Fakultet("biznesni boshqarish" , "Munisa shermantovna" , "29")
# print(Fakultet.malumot())
# 26
# class Avto:
#     def __init__(self, narx , madel , tezlik):
#         self.narx = narx
#         self.madel = madel
#         self.tezlik = tezlik

#     def info(self):
#         return f"narx: {self.narx}, madel: {self.madel}, tezlik: {self.tezlik}"
    
# avto = Avto("6000$" , "BMW" , "300+")
# print(avto.info())
# 27
# class Kasalxona:
#     def __init__(self,ism , yosh ,tajriba):
#         self.ism = ism
#         self.yosh = yosh
#         self.tajriba = tajriba

#     def info(self):
#         return f"Shifokor ism: {self.ism},Shifokor yosh: {self.yosh},Shifokor tajriba: {self.tajriba}"
# kasalxona = Kasalxona("ali" , "32" , "ortacha")
# print(Kasalxona.info())
# 28
# class Oyinchi:
#     def __init__(self,ism ,level ,bal):
#         self.ism = ism
#         self.level = level
#         self.bal = bal

#     def info(self):
#         return f"Oyinchi ism: {self.ism},oyinchi level: {self.level},oyinchi bal: {self.bal}"
# oyinchi = Oyinchi("ali" , "76" ,"50/47")
# print(oyinchi.info())
# 29
# class Oyin:
#     def __init__(self,ism ,oyin_yili ,bal , misiya):
#         self.ism = ism
#         self.oyin_yili = oyin_yili
#         self.bal = bal
#         self.misiya = misiya

#     def info(self):
#         return f"Oyin ism: {self.ism}\noyin yil: {self.oyin_yili}\noyin bal: {self.bal}\noyin misiya:{self.misiya}\n"
    
# oyin = Oyin("Fudbol 2026" , "2022" ,"50/47" , "oyin ichida xar bir golga 1 bal olasiz")
# print(oyin.info())
# 30
# class Restaran:
#     def __init__(self , minyu , narxi):
#         self.minyu = minyu
#         self.narxi = narxi

#     def info(self):
#         return f"Ovqat minyu  : {self.minyu}\nOvqat narxi : {self.narxi}\n"
    
# restaran = Restaran("palov  manti  somsa  shashlik" , "  35       45     10      13")
# print(restaran.info())
# 31
# class Taom:
#     def __init__(self, nom , narx , kaloriya):
#         self.nom = nom
#         self.narx  =narx
#         self.kaloriya = kaloriya

#     def info(self):
#         return f"Ovqat nomi : {self.nom}\nOvqat narxi : {self.narx}\novqat qaloriya: {self.qaloriya}\n" 
# taom = Taom("palov  manti  somsa  shashlik" , "  35       45     10      13" , "600 800 , 350 500 , 250 350 , 220 260")
# print(taom.info())
# 32
# class Restaran:
#     def __init__(self , minyu ,  nom , narx):
#         self.minyu = minyu
#         self.nom = nom
#         self.narx = narx

#     def info(self):
#         return f"Ovqatlar minyu:{self.minyu}\nOvqat nom:{self.nom}\novqatlar narx:{self.narx}"
    
# restaran = Restaran("palov  manti  somsa  shashlik" , "  35       45     10      13")
# print(restaran.info())



# 33
# class Kampyuter:
#     def __init__(self ,kompyuter ):
#         self.kompyuter = kompyuter
#         self.kompyuterlar = []

#     def add_dastur(self,dastur_nomi):
#         self.kompyuterlar.append(dastur_nomi)

#     def show_dastur(self):
#         return self.kompyuterlar
    
# kampyuter = Kampyuter("HP")
# kampyuter.add_dastur("Word")
# kampyuter.add_dastur("Egthel")
# kampyuter.add_dastur("Visual Studiyo")
# 34
# class Dastur:
#     def __init__(self, nom, versiya, ishlab_chiquvchi):
#         self.nom = nom
#         self.versiya = versiya
#         self.ishlab_chiquvchi = ishlab_chiquvchi

#     def malumot(self):
#         return f"Dastur nomi: {self.nom}\nVersiya: {self.versiya}\nIshlab chiquvchi: {self.ishlab_chiquvchi}"



# d1 = Dastur("ChatGPT", "5.0", "OpenAI")


# print(d1.malumot())
# 35
# class Bank:
#     def __init__(self , ism , yosh , balans):
#         self.ism = ism
#         self.yosh = yosh
#         self.balans = balans

#     def info(self):
#         return f"mijoz ism :{self.ism}\nmijoz yoshi"

# 36
# class Mijoz:
#     def __init__(self, ism, balans=0):
#         self.ism = ism
#         self.balans = balans

#     def malumot(self):
#         return f"Mijoz: {self.ism}, Balans: {self.balans} so'm"

#     def pul_qoshish(self, summa):
#         self.balans += summa

#     def pul_ayirish(self, summa):
#         if summa <= self.balans:
#             self.balans -= summa
#         else:
#             print("Balansda yetarli mablag' mavjud emas!")
# 37
# class Sinif:
#     def __init__(self ,fanlari ):
#         self.fanlari = fanlari
#         self.fanlar = []

#     def add_dastur(self,dastur_nomi):
#         self.fanlar.append(dastur_nomi)

#     def show_dastur(self):
#         return self.fanlar
    
# sinif = Sinif("8A")
# sinif.add_dastur("8B")
# sinif.add_dastur("8D")
# sinif.add_dastur("8F")
# 38
# class Fan:
#     def __init__(self , nom , oqtuvchi_ismi , oqtuvchi_tajribasi):
#         self.nom = nom
#         self.oqtuvchi_ismi = oqtuvchi_ismi
#         self.oqtuvchi_tajribasi = oqtuvchi_tajribasi

#     def info(self):
#         return f"Fan nom:{self.nom}\noqtuvchi_ismi:{self.oqtuvchi_ismi}\noqtuvchi_tajribasi:{self.oqtuvchi_tajribasi}"
    
# fan = Fan("matematika" , "ali" , "prafisianal") 
# print(fan.info())
# 39
# class Universitet:
#     def __init__(self , talaba_ismi , ustoz_ismi):
#         self.talaba.ismi = talaba_ismi
#         self.ustoz.ismi = ustoz_ismi

#     def info(self):
#         return f"talaba_ismi:{self.talaba_ismi}\mustoz_ismi:{self.ustoz_ismi}\n"

# universitet1 = Universitet("ali","vali","xasan","xusan","umid")
# universitet2 = Universitet("murod")
# print(universitet1.info(),universitet2.info())
# 40

# class Student:
#     def __init__(self, name):
#         self.name = name   # public atribut

# s = Student("Ali")
# print(s.name)  # bemalol ishlaydi

# class Person:
#     def __init__(self, age):
#         self._age = age   # protected

# class Student(Person):
#     def show_age(self):
#         print(self._age)


# import json 
# data = {"name": "Ali", "age": 20}
# import csv

# with open("data.csv", "w", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerow(["ism", "yosh"])
#     writer.writerow(["Ali", 20])










# import psycopg2

# ulanish = psycopg2.connect(
#     host="localhost",
#     database="postgres",
#     user="postgres",
#     password="vorislar2026"
# )

# ulanish.autocommit = True
# ulash = ulanish.cursor()


# ulash.execute("CREATE DATABASE vorislar")
# print("Database yaratildi")


# ulash.execute(
#     """
#     CREATE TABLE foydalanuvchilar(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )

    #  """
# )

                                                                                                                                                                                                                                                               
                                                                                                                                                                                                                                                               
                                                                                                                                                                                                                                                               
                                                                                                                                                                                                                                                               
                                                                                                                                                                                                                                                               
from db import db_connect

conn = db_connect()
cur = conn.cursor()
conn.autocommit = True

cur.execute(
    "CREATE DATABASE universitet"
)
print("Database yaratiladi")

cur.execute("""
    CREATE TABLE talabalar(
        id SERIAL PRIMARY KEY,
        name VARCHAR(100)
    )
""")
print("Jadval yaratildi")

cur.execute("""
    CREATE TABLE kurslar(
        id SERIAL PRIMARY KEY,
        name VARCHAR(100)
    )
""")
print("Jadval yaratildi") 






























































































































