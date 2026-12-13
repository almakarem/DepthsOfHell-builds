import json, struct, numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def read(p):
    b=open(p,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; js=json.loads(b[20:20+L]); o=20+L
    bl=struct.unpack('<I',b[o:o+4])[0]; bin_=b[o+8:o+8+bl]; return js,bytearray(bin_)
def acc(js,bin_,i):
    a=js['accessors'][i]; bv=js['bufferViews'][a['bufferView']]; dt=CT[a['componentType']]; n=NC[a['type']]
    off=bv.get('byteOffset',0)+a.get('byteOffset',0); st=bv.get('byteStride',0); isz=np.dtype(dt).itemsize*n
    if st and st!=isz:
        raw=np.frombuffer(bytes(bin_),np.uint8,count=st*(a['count']-1)+isz,offset=off)
        arr=np.lib.stride_tricks.as_strided(raw,(a['count'],isz),(st,1)).copy().view(dt).reshape(a['count'],n)
    else: arr=np.frombuffer(bytes(bin_),dt,count=a['count']*n,offset=off).reshape(a['count'],n)
    if a.get('normalized'): arr=arr.astype(np.float32)/np.iinfo(dt).max
    return arr
def write(p,js,bin_):
    while len(bin_)%4: bin_+=b'\0'
    js['buffers'][0]['byteLength']=len(bin_)
    j=json.dumps(js,separators=(',',':')).encode()
    while len(j)%4: j+=b' '
    out=b'glTF'+struct.pack('<II',2,12+8+len(j)+8+len(bin_))+struct.pack('<I',len(j))+b'JSON'+j+struct.pack('<I',len(bin_))+b'BIN\0'+bytes(bin_)
    open(p,'wb').write(out)
