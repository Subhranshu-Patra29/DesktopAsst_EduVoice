# --------------------------------------------------------------------------------------------------------
#                                         IMPORTING LIBRARIES

from mysql.connector import connection

# --------------------------------------------------------------------------------------------------------

def connect_to_mysql():
    mydb = None
    try:
        mydb = connection.MySQLConnection(
            user = 'root', 
            password = 'dhanna',
            host = 'localhost',
            database = 'eduvoice')
        print("Connection Successful!!!")
        return mydb
    except Exception as e:
        print("Database connection failure.")
        print(format(e))
    
connect_to_mysql()