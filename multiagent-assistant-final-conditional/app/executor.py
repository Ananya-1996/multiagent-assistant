from app.tools import weather,calendar,task,notes,general
MAP={'weather':weather,'calendar':calendar,'task':task,'notes':notes,'general':general}
def execute(steps):
 res=[];ok=False
 for s in steps:
  if s.get('condition')=='after_calendar' and not ok:
   res.append({'msg':'⚠️ Notes skipped (meeting not scheduled)'});continue
  r=MAP[s['tool']](s['input']);res.append(r)
  if s['tool']=='calendar' and 'scheduled' in r['msg'].lower(): ok=True
 return res
