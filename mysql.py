import pymysql as mq
# Server Name -> localhost
# Username -> root
# Password -> ''

myobj = mq.connect("localhost", "root", "")
cursorobj = myobj.cursor()

try:
    db = "create database school"
    cursorobj.execute(db)
    print("database created")
except:
    print("database error.")