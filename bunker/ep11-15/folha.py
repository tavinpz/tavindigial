import glob,sys
from PIL import Image
d,saida,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]);ini=int(sys.argv[4]) if len(sys.argv)>4 else 0;qt=int(sys.argv[5]) if len(sys.argv)>5 else 99
fs=sorted(glob.glob(d+'/*.jpeg'))[ini:ini+qt];w=1920//cols;h=w*9//16;im=Image.new('RGB',(w*cols,h*(-(-len(fs)//cols))))
for i,f in enumerate(fs): im.paste(Image.open(f).resize((w,h)),(w*(i%cols),h*(i//cols)))
im.save(saida,quality=88)
