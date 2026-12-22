import re,sys,os
root=sys.argv[1]
for dp,dn,fn in os.walk(root):
    for f in fn:
        if f.endswith('.cpp'):
            p=os.path.join(dp,f); s=open(p,errors='ignore').read()
            for m in re.finditer(r'create_(subscription|publisher)<([\w:]+)>\s*\(\s*"([^"]+)"',s):
                print(p[len(root)+1:].split('/src/')[0], 'SUB' if m.group(1)=='subscription' else 'PUB', m.group(3), m.group(2).replace('::msg::','/'))
