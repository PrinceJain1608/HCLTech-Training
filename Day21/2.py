# from mysql import connector
import mysql.connector as sql
conn=sql.connect(
                host="localhost",
                user="root",
                password="1234",
                )
conn.autocommit=True   # for auto commit
cur=conn.cursor()
print(id(cur))
cur.execute("use newData;")
cur.execute("select * from student;")
# while True:
#   data=cur.fetchone()
#   if data==None:
#     break
#   print(data)
# print(cur.fetchmany(0))
print(cur.fetchall())
print(cur.fetchsets())
# cur.close()

# conn.close()
