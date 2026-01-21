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
query="insert into student values(%s,%s,%s);"
data=[(104,'Janvi',98.45),(105,'Manish',84.45),(107,'Naresh',66)]
cur.executemany(query,data)
# cur.close()

# conn.close()
