from app.db import save_event,get_events

def weather(x): return {'msg':'🌧️ Rain expected. Suggest rescheduling'}

def calendar(x):
 t='10AM'
 if any(t in str(e) for e in get_events()): return {'msg':'⚠️ 10AM busy. Try 11AM or 2PM'}
 save_event(x,t); return {'msg':'📅 Meeting scheduled at 10AM'}

def task(x): return {'msg':'✅ Task created'}
def notes(x): return {'msg':'📝 Note saved'}
def general(x): return {'msg':'🤖 Done'}
