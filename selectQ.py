import pymysql as mq
mysql = mq.connect("localhost", "root", "", "school")

mycursor = mysql.cursor()

print("{:<15} {:<20} {:<20} {:<10}".format("Student Id", "Student Name", "Student Email", "Student Class"))
try:
    sql = "Select * from student"
    mycursor.execute(sql)
    sdata = mycursor.fetchall()

    for s in sdata:
        print("{:<15} {:<20} {:<20} {:<10}".format(s[0], s[1], s[3], s[2]))
except:
    print("Error..")