import mysql.connector

mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password="sachin@686",
    database="Employee"
)
db_cursor=mydb.cursor()
db_cursor.execute("create table emp(emp_id int,emp_name varchar(20),DOJ date)")
print("table created")
                  

