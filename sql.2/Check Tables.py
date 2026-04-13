#Imagine that you are part of the Data Analytics team of the Mavericks Cricket Team. A database is provided to you that consists of all the details and statistics of the team. For analyzing the data of the Player_Match table, perform the following tasks to check the presence of null values.
import sqlite3
# create the database
conn = sqlite3.connect('mavericks_cricket.sqlite')
# create a cursor object
cursor = conn.cursor()
create_table_query = '''CREATE TABLE IF NOT EXISTS Player_Match (
    Player_ID INTEGER,
    Match_ID INTEGER,
    Runs_Scored INTEGER,
    Wickets_Taken INTEGER
)'''
# execute the query to create the table
cursor.execute(create_table_query)
# check for null values in the Player_Match table
cursor.execute("SELECT * FROM Player_Match WHERE Player_ID IS NULL OR Match_ID IS NULL OR Runs_Scored IS NULL OR Wickets_Taken IS NULL")
# fetch all the results
results = cursor.fetchall()
# check if there are any null valuesq
if len(results) > 0:
    print("There are null values in the Player_Match table.")
else:   
    print("There are no null values in the Player_Match table.")
# close the connection
conn.close()