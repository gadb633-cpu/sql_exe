
import mysql.connector

def run_query(sql):
    connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="kodkod",
    database="school",
    use_pure=True
    )
    try:
        cursor = connection.cursor()
        cursor.execute(sql)
        print("OK:", "->", cursor.fetchall())
        connection.commit()
    finally:
        connection.close()

# database_and_mysql_exercise
# exe 1 
#  1. 2 row
#  2. 4 Colum
#  3. num 1 because name it's can be same

# # exe 2
# run_query('''
#             CREATE TABLE students(
#             id INT AUTO_INCREMENT PRIMARY KEY,
#             name VARCHAR(20),
#             age INT,
#             email VARCHAR(50)
#             );
#         ''')

# exe 3
