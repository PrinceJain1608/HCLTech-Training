# from mysql import connector
import mysql.connector as sql
conn=sql.connect(
                host="localhost",
                user="root",
                password="1234",
                )
conn.autocommit=True   # for auto commit
cur=conn.cursor()
cur.execute("create database if not exists newData;")
cur.execute("use newData;")
cur.execute("create table if not exists student(roll int,name varchar(50),percentage float);")
#cur.execute("insert into student values(101,'Prince',90)")  # use '' instead of "" because of this is python

# if want to take input from user
while True:
  roll=int(input("Enter Roll Number  : "))
  name=input("Enter Name : ")
  per=float(input("Enter Percentage : "))
  query=f"insert into student values({roll},'{name}','{per}');"
  cur.execute(query)
  n=input("Wanna or More?(Y/N): ")
  if(n.lower()=="n"):
     break
cur.close()
conn.close()