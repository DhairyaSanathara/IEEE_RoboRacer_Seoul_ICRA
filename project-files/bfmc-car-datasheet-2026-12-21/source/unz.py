import zipfile,zstandard,struct,json,os,sys
src='/tmp/f3z'; out='/tmp/f3zx'
d=json.load(open(src+'/DesignDescription.json'))
names={o['relativePath']:o['friendlyName'] for g in d['designDescription']['designGraphs'] for o in g['designObjects']}
for f,n in names.items():
    z=zipfile.ZipFile(os.path.join(src,f)); fh=open(os.path.join(src,f),'rb')
    od=os.path.join(out,n); os.makedirs(od,exist_ok=True)
    for i in z.infolist():
        if i.is_dir(): continue
        fh.seek(i.header_offset); h=fh.read(30); nl,el=struct.unpack('<HH',h[26:30])
        fh.seek(i.header_offset+30+nl+el); raw=fh.read(i.compress_size)
        if i.compress_type==93: data=zstandard.ZstdDecompressor().decompressobj().decompress(raw)
        elif i.compress_type==0: data=raw
        else: data=z.read(i)
        p=os.path.join(od,i.filename.replace('FusionAssetName[Active]/','')); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
print('ok')
