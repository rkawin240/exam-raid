import docx,sys
from docx.table import Table
from docx.text.paragraph import Paragraph
d=docx.Document(sys.argv[1])
seen=set()
for el in d.element.body.iterchildren():
    tag=el.tag.split('}')[1]
    if tag=='p':
        t=Paragraph(el,d).text.strip()
        if t: print(t)
    elif tag=='tbl':
        for r in Table(el,d).rows:
            cells=[]
            for tc in r._tr.tc_lst:
                ps=[''.join(x.text or '' for x in p.iter() if x.tag.endswith('}t')) for p in tc.iter() if p.tag.endswith('}p')]
                t='¶'.join(p for p in ps if p.strip()).strip()
                cells.append(t)
            print(' | '.join(cells))
