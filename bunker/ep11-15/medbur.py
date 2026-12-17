import subprocess,numpy as np,sys
raw=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-map","0:a:0","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32)/32768;w=800;n=len(a)//w;db=20*np.log10(np.sqrt((a[:n*w].reshape(n,w)**2).mean(1)+1e-12));f=np.percentile(db,80);r={}
for lim in (8,10,12):
    low=db<f-lim;h=0;i=6
    while i<n-6:
        if low[i]:
            j=i
            while j<n-6 and low[j]:j+=1
            h+=j-i>=5;i=j
        else:i+=1
    r[lim]=h
print('buracos',r,'fala',round(float(f),1))
