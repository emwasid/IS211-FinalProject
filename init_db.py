import sqlite3

def create_database():
    connection = sqlite3.connect('fantasy.db')
    cursor = connection.cursor()

    schema_file = open('schema.sql', 'r')
    cursor.executescript(schema_file.read())
    schema_file.close()


    #cursor.execute('select * from players')
    #print(cursor.fetchall())

    connection.commit()
    connection.close()
    print('fantasy.db is ready.')

if __name__ == '__main__':
    create_database()
