import json,sys
d=json.load(open(sys.argv[1]))
c=d.get('content',d)
print('TITLE',c.get('title'))
def text_of(elems,out,objs):
    for e in elems:
        if 'paragraph' in e:
            s=''
            for r in e['paragraph'].get('elements',[]):
                if 'textRun' in r:
                    t=r['textRun']['content']; l=r['textRun'].get('textStyle',{}).get('link',{}).get('url')
                    s+=t if not l else t.rstrip('\n')+f' <{l}>'+('\n' if t.endswith('\n') else '')
                elif 'inlineObjectElement' in r: s+='[IMAGE:'+r['inlineObjectElement'].get('inlineObjectId','')+']'
                elif 'richLink' in r: s+='[LINK:'+r['richLink'].get('richLinkProperties',{}).get('uri','')+']'
            out.append(s)
        elif 'table' in e:
            out.append('[TABLE]')
            for row in e['table']['tableRows']:
                cells=[]
                for cell in row['tableCells']:
                    o=[];text_of(cell['content'],o,objs);cells.append(' '.join(x.strip() for x in o))
                out.append('| '+' | '.join(cells)+' |')
            out.append('[/TABLE]')
        elif 'sectionBreak' in e: pass
        elif 'tableOfContents' in e:
            o=[];text_of(e['tableOfContents']['content'],o,objs);out.append('[TOC]'+''.join(o))
def walk(tabs,depth=0):
    for t in tabs:
        p=t['tabProperties']; dt=t.get('documentTab',{})
        out=[];text_of(dt.get('body',{}).get('content',[]),out,None)
        txt=''.join(out)
        objs=dt.get('inlineObjects',{})
        print(f"\n===== TAB depth{depth} id={p.get('tabId')} title={p.get('title')!r} chars={len(txt)} images={len(objs)}")
        open(f"/tmp/r3/docs/{sys.argv[2]}_tab_{p.get('tabId')}.txt",'w').write(txt)
        walk(t.get('childTabs',[]),depth+1)
walk(c.get('tabs',[]))
