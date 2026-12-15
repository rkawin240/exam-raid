import json,base64
Q=json.load(open('/tmp/ex/questions.json',encoding='utf8'))
IM=json.load(open('/tmp/game/lib/imgs.json'))
bank=[]
for s in Q:
    items=[];key=''
    for q in s['items']:
        it={k:q[k] for k in ('n','part','title','passage','stem','options','explain')}
        if s['id']=='mock' and q['n']==11: it['img']='mock11'
        if s['id']=='p2' and q['n']==3: it['img']='p2_3'
        if s['id']=='p3' and q['n']<=4: it['img']='p3A'
        items.append(it); key+=str(q['answer'])
    ob=''.join(chr(ord(c)^((i*7+13)%31+1)) for i,c in enumerate(key))
    bank.append({'id':s['id'],'name':s['name'],'k':base64.b64encode(ob.encode('latin1')).decode(),'items':items})
def js(o): return json.dumps(o,ensure_ascii=False).replace('<','\\u003c')
h=open('/tmp/game/src/app.html',encoding='utf8').read()
h=h.replace('/*BANK*/',js(bank)).replace('/*IMGS*/',js(IM))
h=h.replace('<script>/*MQTT*/</script>','<script>'+open('/tmp/game/lib/mqtt.min.js').read().replace('</script','<\\/script')+'</script>')
h=h.replace('<script>/*QR*/</script>','<script>'+open([__import__('glob').glob('/tmp/npmdl/x_qrcode*/package/dist/qrcode.js')][0][0]).read()+'</script>')
import os;os.makedirs('/tmp/game/dist',exist_ok=True)
open('/tmp/game/dist/index.html','w',encoding='utf8').write(h)
print(len(h))
