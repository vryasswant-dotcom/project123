import mysql.connector
import pandas as pd

con=(mysql.connector.
     connect(host="localhost",user="root",password="26102006",database="employee"))
print("successfully connected")
cursor=con.cursor()

def insert():
    id=int(input("enter a number:"))
    username=input("enter the name:")
    query="insert into dd values(%s,%s)"
    cursor.execute(query,(id,username))
    con.commit()
    print("successfully inserted")

def update():
    id1=int(input("enter a number:"))
    username1=input("enter the name:")
    query="update dd set name=%s where id=%s"
    cursor.execute(query,(username1,id1))
    con.commit()
    print("successfully updated")

def upload_file():
   
    df = pd.read_csv(r"C:\Users\V.R YASSWANT\OneDrive\Documents\Desktop\circuits.csv")
    df = df.where(pd.notnull(df), None)
    query="insert into circuits_table (circuitId, circuitRef, name, location, country, lat, lng, alt) values (%s, %s, %s, %s, %s, %s, %s, %s)"
    
    for index, row in df.iterrows():
        cursor.execute(query, tuple(row))
        
    con.commit()
    print("successfully uploaded file details")

while True:
    print("1: Insert 2: Update 3: Upload File 4: Exit")
    choice=int(input("enter the choice:"))
    if choice==1:
        insert()
    elif choice==2:
        update()
    elif choice==3:
        upload_file()
    else:
        break
