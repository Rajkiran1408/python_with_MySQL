import mysql.connector
from tabulate import tabulate



try:
    connector = mysql.connector.connect(
        host="localhost",
        user="vscode_user",
        password="rajkiran@123",
        database="python_db"
    )

    if connector.is_connected():
        print("Connected to MySQL database")
    else:
        print("Failed to connect to MySQL database")

except mysql.connector.Error as err:
    print(f"Error: {err}")




def insert(name , age, city):
    res = connector.cursor()
    sql = "INSERT INTO user(name,age,city) value(%s,%s,%s)"
    user = (name,age,city)
    res.execute(sql,user)

    connector.commit()
    print("Data insert successfully")

def update(name, age , city,id):
    res = connector.cursor()
    sql = "UPDATE user SET name=%s,age=%s,city=%s where id=%s"
    user = (name,age,city,id)
    res.execute(sql,user)

    connector.commit()
    print("Data update successfully")

def select():
    res = connector.cursor()
    sql = " SELECT * FROM user"
    res.execute(sql)

    result = res.fetchall()
    print(tabulate(result,headers=["Id","Name","Age","City"]))

def delete(id):
    res = connector.cursor()
    sql = "DELETE FROM user WHERE id=%s"
    user = (id,)
    res.execute(sql,user)

    connector.commit()
    print("Data Delete successfully")

while True:
    print("1.Insert Data")
    print("2.Update Data")
    print("3.Select Data")
    print("4.Delete Data")
    print("5.Exit")
    
    choice = int(input("Enter your choice : "))
    if(choice==1):
        name  = input("Enter the name : ")
        age = input("Enter the age : ")
        city = input("Enter the city : ")
        # sql = "insert into user(name,age,city) values(%s,%s,%s)"
        insert(name,age,city)
    elif(choice == 2):
        name  = input("Enter the name : ")
        age = input("Enter the age : ")
        city = input("Enter the city : ")
        id = input("Enter the Id : ")

        update(name,age,city,id)
    elif(choice == 3):
        select()
    elif(choice == 4):
        id = input("Enter the Id : ")
        delete(id)
    elif(choice == 5):
        quit()
    else:
        print("please enter a valid choice")