import mysql.connector

mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password="sachin@686"
)
db_cursor=mydb.cursor()
db_cursor.execute("create database Employee")
print("database created")
