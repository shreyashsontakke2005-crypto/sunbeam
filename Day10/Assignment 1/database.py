import mysql.connector

def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        port="3307",
        user="root",
        password="0910shreyash",
        database="smart_agriculture"
    )
    return con