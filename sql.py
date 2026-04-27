import pymysql

# 1 - masala

# class Mysql:
#     def __init__(self):
#         self.connectDb()
#         self.CreateDb()

#     def connectDb(self):
#         self.db = pymysql.connect(
#             host="localhost",
#             user="root",
#             password="1234"
#         )
#         self.c = self.db.cursor()


#     def CreateDb(self):
#         self.c.execute("CREATE DATABASE IF NOT EXISTS COMPANY")
#         self.c.execute("USE COMPANY")

#     def createTb(self):
#         self.c.execute('''CREATE TABLE IF NOT EXISTS COMPANY(name VARCHAR(50), 
#                        Location VARCHAR(50), 
#                        Capital decimal(2,1), 
#                        employees_count int, 
#                        establishedAt VARCHAR(50),  
#                        monthly_expenses int)''')
#     def InsertTb(self, name, joylashuv, capital, ishchi_soni, asoschi, xarajatlar):
#         self.c.execute(f'''INSERT INTO COMPANY VALUES("{name}","{joylashuv}",{capital},{ishchi_soni},"{asoschi}", {xarajatlar})''')
#         self.db.commit()

#     def tartiblash(self):
#         self.c.execute('''select * from company order by name;''')
#         return self.c.fetchall()  
      
#     def capitalord(self):
#         self.c.execute('''select * from company order by capital desc''')
#         return self.c.fetchall()
#     def low_worker(self):
#         self.c.execute("select * from company order by employees_count;")
#         return self.c.fetchone()
#     def tashkent_print(self):
#         self.c.execute('select * from company where location = "Tashkent"')
#         print(self.c.fetchall(), end = "\n\n")
#     def location_count(self):
#         self.c.execute("select json_arrayagg(name), count(location) as nechtaligi, json_arrayagg(establishedAt) from company group by location;")
#         return self.c.fetchall()
        
    
    


# A1 = Mysql()
# A1.CreateDb()
# A1.createTb()
# a = int(input("nechta malumot kiritasiz: "))
# for i in range(a):
#     A1.InsertTb(input("name: "), input("location: "), float(input("Capital")), int(input("Employess count: ")), input("EstablishedAt: "), input("monthly_expenses: "))
# for i in A1.tartiblash():
#     print(i)
# print(end = "\n\n")    
# for i in A1.capitalord():
#     print(i)
# print(end = "\n\n") 
# print(A1.low_worker(), end = "\n\n")
# A1.tashkent_print()
# for i in A1.location_count():
#     print(i)
# print(end = "\n\n")



# 2-masala


class Mysql:
    def __init__(self):
        self.connectDb()
        self.CreateDb()

    def connectDb(self):
        self.db = pymysql.connect(
            host="localhost",
            user="root",
            password="1234"
        )
        self.c = self.db.cursor()

    def CreateDb(self):
        self.c.execute("create database if not exists company")
        self.c.execute("USE COMPANY")
    def CreateTb(self):
        self.c.execute('''CREATE TABLE IF NOT EXISTS RESTORANLAR(ID INT, 
                       NAME VARCHAR(50),
                       ADRESS VARCHAR(100),
                       maxFoodPrice INT,
                       MinFoodPrice INT,
                       EMPLOYESSCOUNT INT,
                       Experience INT)''')
    def InsertTb(self,id, name, adress, max, min, employes, exprince):
        self.c.execute(f'''INSERT INTO RESTORANLAR VALUES({id},"{name}", "{adress}", {max}, {min}, {employes}, {exprince})''')
        self.db.commit()

    def MRsaralash(self):
        self.c.execute('''select * from restoranlar where name like "M%R" order by maxfoodprice;''')
        return self.c.fetchall()
    def minfood(self):
        self.c.execute('''select * from restoranlar order by minfoodprice limit 3;''')
        return self.c.fetchall()
    

    def info(self):
        self.c.execute("select * from restoranlar;")
        return self.c.fetchall()
    def uch(self):
        self.c.execute("SELECT NAME, MAXFOODPRICE FROM (SELECT NAME, MAXFOODPRICE, EXPERIENCE FROM RESTORANLAR ORDER BY MAXFOODPRICE DESC LIMIT 4) AS top4 ORDER BY EXPERIENCE DESC;")
        return self.c.fetchall()
    

oshxona = Mysql()
oshxona.CreateTb() 
a = int(input("Nechta malumot kiritasiz: "))
# for i in range(a):
#     oshxona.InsertTb(int(input("Id: ")), input("Nom: "), input("Manzil: "), int(input("maxprice: ")), int(input("Min price: ")), int(input("Employesscount: ")), int(input("Tajribasi: ")))
for i in oshxona.info():
    print(i)
print("boshi r bn boshlanib r bn tugaydiganlari", end = "\n\n")    
for i in oshxona.MRsaralash():    
    print(i)
print("ovqatlari eng arzon uchta oshxona",end="\n\n")
for i in oshxona.minfood():    
    print(i)
print("3 - shart", end = "\n\n")
for i in oshxona.uch():
    print(i)