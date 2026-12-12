import os,bisect
os.chdir(os.getenv('MAKEFUN_INPUT_DIR','/input'));f,=os.listdir();a=[*open(f)][2::2]
os.chdir(os.getenv('MAKEFUN_OUTPUT_DIR','/output'));w=open(f[:-2]+'out','w').write
for s in a:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect_left(t,x);t[i:i+1]=x,
 w(f'{len(t)}\n')
