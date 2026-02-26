import mysql.connector

mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password="sachin@686"
)
print(mydb,"connected")
