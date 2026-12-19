"""Validate the actual rendered PNGs without altering their bytes."""
import struct,zlib,json,hashlib
from pathlib import Path
S=Path(__file__).resolve().parent

def png(path):
    data=path.read_bytes();assert data[:8]==b'\x89PNG\r\n\x1a\n';offset=8;compressed=[]
    while offset<len(data):
        size,kind=struct.unpack('>I4s',data[offset:offset+8]);body=data[offset+8:offset+8+size];crc=struct.unpack('>I',data[offset+8+size:offset+12+size])[0];assert zlib.crc32(kind+body)&0xffffffff==crc
        if kind==b'IHDR':w,h,depth,color,comp,filt,interlace=struct.unpack('>IIBBBBB',body)
        if kind==b'IDAT':compressed.append(body)
        offset+=size+12
    assert depth==8 and color in (2,6) and interlace==0
    channels=3 if color==2 else 4;stride=w*channels;raw=zlib.decompress(b''.join(compressed));prior=bytearray(stride);pos=0;pixels=[]
    for y in range(h):
        f=raw[pos];row=bytearray(raw[pos+1:pos+1+stride]);pos+=stride+1
        for i in range(stride):
            left=row[i-channels] if i>=channels else 0;up=prior[i];ul=prior[i-channels] if i>=channels else 0
            if f==1:predict=left
            elif f==2:predict=up
            elif f==3:predict=(left+up)//2
            elif f==4:
                p=left+up-ul;ds=[abs(p-left),abs(p-up),abs(p-ul)];predict=[left,up,ul][ds.index(min(ds))]
            else:assert f==0;predict=0
            row[i]=(row[i]+predict)&255
        pixels.extend(tuple(row[i:i+3]) for i in range(0,stride,channels));prior=row
    assert pos==len(raw)
    return w,h,pixels,data

records=[]
for path in sorted(S.glob('*/results/*/gimp/*/supplement10/*.png')):
    parts=path.relative_to(S).parts;arch=parts[0];mode=parts[4];name=path.name;w,h,pixels,data=png(path)
    expected=(250,375) if 'vertical' in name else (375,250);n=len(pixels)
    red=[r for r,g,b in pixels if r>g+32 and r>b+32];white=sum(min(p)>240 for p in pixels);black=sum(max(p)<25 for p in pixels);green=sum(g>r+30 and g>b+15 for r,g,b in pixels)
    checks={'dimensions':(w,h)==expected,'white_background':white>n*.25,'red_sphere':len(red)>n*.12,'black_text':black>200,'radial_shading':len(red)>0 and max(red)-min(red)>100,'shadow':green>20 if 'default' in name else green<10}
    records.append({'architecture':arch,'mode':mode,'file':str(path),'sha256':hashlib.sha256(data).hexdigest(),'width':w,'height':h,'checks':checks,'white_pixels':white,'red_pixels':len(red),'black_pixels':black,'green_shadow_pixels':green,'passed':all(checks.values())})
result={'images':records,'count':len(records),'all_passed':bool(records) and all(v['passed'] for v in records),'method':'PNG CRC/decompression, dimensions, white background, red sphere, black text, shading range and green shadow presence/absence; visual review recorded separately.'}
(S/'png-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'count':len(records),'all_passed':result['all_passed'],'failed':[v for v in records if not v['passed']]}))
