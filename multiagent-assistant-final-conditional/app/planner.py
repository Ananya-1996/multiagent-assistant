def plan(text):
 t=text.lower();steps=[]
 if 'schedule' in t: steps+=[{'tool':'weather','input':text},{'tool':'calendar','input':text}]
 if 'task' in t: steps.append({'tool':'task','input':text})
 if 'note' in t: steps.append({'tool':'notes','input':text,'condition':'after_calendar'})
 return steps or [{'tool':'general','input':text}]
