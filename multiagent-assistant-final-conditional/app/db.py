import sqlite3
conn=sqlite3.connect('data.db',check_same_thread=False)
cur=conn.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, text TEXT, time TEXT)')
conn.commit()
def save_event(text,time):
 cur.execute('INSERT INTO events(text,time) VALUES(?,?)',(text,time));conn.commit()
def get_events():
 return cur.execute('SELECT * FROM events').fetchall()
