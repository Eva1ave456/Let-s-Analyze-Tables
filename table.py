import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('Opened data successfully')

# Read SQL query for gettting all the table of databae into a dataframe
import pandas as pd 
tables = pd.read_sql("""SELECT *
                        FROM sqlite_master
                        WHERE type='table';""", conn)
tables
# Check team id of all terms
teams = pd.read_sql("""SELECT *
                       FROM Team;""", conn)
teams

# Read Table from the database into dataframe
matches = pd.read_sql("""SELECT *
                         FROM Match;""", conn)
matches

#Check details of all the matches won by Mumbai Indians
MI_wins = pd.read_sql("""SELECT *
                         FROM Match
                         WHERE Match_Winner == 7;""", conn)
MI_wins

# Chech details of all the matches won by Munbai Indians in last two seasons
MI_S8_S9 = pd.read_sql("""SELECT * 
                          FROM Team
                          WHERE Match_Winner == 7 and Season_Id IN (8,9):""", conn)
MI_S8_S9

new_teams = pd.read_sql("""SELECT *
                           FROM Team
                           WHERE Team_Name LIKE 'De%';""", conn)
new_teams

#Check the minimum and maximum win_margin of all the matches
min_max_margin = pd.read_sql("""SELECT MIN(Win_Margin), MAX(Win_Margin)
                                From Match:""",conn)
min_max_margin
