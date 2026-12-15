import re,json,sys
D='/tmp/ex/'
def lines(f):
    return [l.replace('​','').rstrip() for l in open(D+f,encoding='utf8')]
HDR=re.compile(r'^(Conversation \d+|Reading \d+|Writing \d+|Section [A-F]|Item \d+\b)')
PART=re.compile(r'^Part (One|Two|Three|1|2|3)\b')
QS=re.compile(r'^(\d+)\.\s*(.*)$')
def opts(line):
    out=[]
    for c in line.split('|'):
        c=c.strip()
        if not c: continue
        m=re.match(r'^([1-4])\.\s*(.+)$',c)
        if not m: return None
        out.append((int(m.group(1)),m.group(2).strip()))
    return out or None
def parse(f,partmap,stopword):
    L=lines(f); items=[]; passage=[]; title=''; part=''; cur=None; started=False
    for l in L:
        s=l.strip()
        if any(s.startswith(w) for w in stopword): break
        if PART.match(s): part=s; started=True; passage=[]; title=''; continue
        if not started or not s: continue
        if s.startswith('เคล็ดลับ'): continue
        if HDR.match(s):
            if s.startswith('Item') and title.startswith('Section'): title=title+' · '+s
            else: title=s
            passage=[]; cur=None; continue
        if cur is not None and len(cur['options'])<4:
            o=opts(s)
            if o and o[0][0]==len(cur['options'])+1:
                cur['options']+= [t for _,t in o]; continue
            if not cur['options']:
                cur['stem'] += ('\n' if cur['stem'] else '')+s; continue
        m=QS.match(s)
        if m and (cur is None or len(cur['options'])==4):
            rest=m.group(2).strip(); stem=rest; op=[]
            if '|' in rest:
                a,b=rest.split('|',1); stem=a.strip(); op=[t for _,t in (opts(b) or [])]
            cur={'n':int(m.group(1)),'part':part,'title':title,'passage':'\n'.join(passage),'stem':stem,'options':op}
            items.append(cur); continue
        # passage line
        if '|' in s:
            a,b=[x.strip() for x in s.split('|',1)]; s=a+' '+b if a.endswith(':') else s.replace(' | ',' ')
        passage.append(s)
    return items
def key(set_idx):
    L=lines('06.txt'); sets=[]; i=-1
    for l in L:
        if l.startswith('ชุดที่'): i+=1; sets.append({'ans':{},'exp':{}}); cur=None; continue
        if i<0: continue
        for m in re.finditer(r'(\d+)\) (\d)',l): sets[i]['ans'].setdefault(int(m.group(1)),int(m.group(2)))
        m=re.match(r'^ข้อ (\d+)\s+ตอบ',l)
        if m: cur=int(m.group(1)); sets[i]['exp'][cur]=[]; continue
        if cur and l.strip() and not l.startswith(('ตัวชี้วัด','Part','Section','การแปลผล','คำอธิบาย')) and '|' not in l:
            sets[i]['exp'][cur].append(l.strip())
        elif l.startswith(('Part','Section','การแปลผล')): cur=None
    return sets[set_idx]
SETS=[('mock','ข้อสอบจำลอง Mock Test (ครบ 3 Part)','02.txt',0,['กระดาษคำตอบ']),
      ('p1','แบบฝึก Part 1: Listening & Speaking','03.txt',1,['บันทึกคำศัพท์']),
      ('p2','แบบฝึก Part 2: Reading','04.txt',2,['บันทึกคำศัพท์']),
      ('p3','แบบฝึก Part 3: Writing','05.txt',3,['บันทึกคำศัพท์'])]
out=[]
for sid,name,f,ki,stop in SETS:
    it=parse(f,None,stop); k=key(ki)
    for q in it:
        q['answer']=k['ans'].get(q['n']); q['explain']=' '.join(k['exp'].get(q['n'],[]))
        if len(q['options'])!=4 or not q['answer']: print('BAD',sid,q,file=sys.stderr)
    out.append({'id':sid,'name':name,'items':it})
    print(sid,len(it),file=sys.stderr)
def fix(o):
    if isinstance(o,str): return o.replace('¶','\n')
    if isinstance(o,list): return [fix(x) for x in o]
    if isinstance(o,dict): return {k:fix(v) for k,v in o.items()}
    return o
out=fix(out)
json.dump(out,open('/tmp/ex/questions.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
