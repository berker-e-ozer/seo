"""Oturum kaydından yalnız kullanıcı ve Claude mesajlarını okunur Markdown'a çevirir."""
import json,re,sys
src,dst=sys.argv[1:3]
out=[];n=0
for l in open(src,encoding='utf-8'):
    try: d=json.loads(l)
    except ValueError: continue
    if d.get('type') not in('user','assistant') or d.get('isSidechain') or d.get('isMeta') or d.get('isCompactSummary'): continue
    c=d.get('message',{}).get('content')
    ps=[c] if isinstance(c,str) else [b.get('text','') for b in c or [] if b.get('type')=='text']
    for t in ps:
        t=re.sub(r'<system-reminder>.*?</system-reminder>','',t,flags=re.S).strip()
        if not t or t.startswith(('Tool loaded','Base directory for this skill','<task-notification','<local-command','<command-','Caveat:','This session is being continued')): continue
        t=re.sub(r'[\w.+-]+@gmail\.com','[e-posta gizlendi]',t)
        t=re.sub(r'\[Image: source: [^\]]*\]','[görsel]',t)
        out.append(f"## {'Kullanıcı' if d['type']=='user' else 'Claude'} ({d.get('timestamp','')[:16].replace('T',' ')})\n\n{t}\n"); n+=1
open(dst,'w',encoding='utf-8').write('# Yazışma\n\n'+'\n'.join(out))
print(n,'mesaj')
