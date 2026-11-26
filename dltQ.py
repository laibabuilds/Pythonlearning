import pymysql as mq
mysql = mq.connect("localhost", "root", "", "school")
cursorobj = mysql.cursor()
st_id = input("Enter The Student Id")
sql = "DELETE From student where st_id=%s"
try:
    cursorobj.execute(sql, st_id)
    mysql.commit()
    print("Student DELETED")
except:
    print("Error")