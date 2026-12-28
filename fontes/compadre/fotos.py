import glob, io, os, sys
from PIL import Image, ImageOps, ImageCms
SRGB = ImageCms.createProfile('sRGB')
def abre(i):
    im = Image.open(glob.glob(f'/home/claude/compadre/wa/{i:08d}-*.jpg')[0])
    icc = im.info.get('icc_profile')
    im = ImageOps.exif_transpose(im).convert('RGB')
    if icc:
        try: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode='RGB')
        except Exception as e: print('icc', i, e)
    return im
def quad(im, cx, cy, s):
    w,h = im.size; side = int(min(w,h)*s)
    x = int(min(max(cx*w - side/2, 0), w-side)); y = int(min(max(cy*h - side/2, 0), h-side))
    return im.crop((x,y,x+side,y+side))
# site: chave -> (foto, cx, cy, s)
SITE = {'muamba':(129,.5,.52,.94),'polvo':(87,.5,.45,1),'favas':(109,.47,.5,1),'bacalhau-braga':(78,.5,.5,1),
 'caril-frango':(97,.5,.62,.84),'robalo':(91,.5,.55,1),'massada':(75,.5,.57,.94),'salmao':(115,.5,.46,1),
 'porco-castanhas':(104,.48,.5,1),'cogumelos':(77,.5,.5,1),'pasteis':(103,.5,.5,1),'carlos':(86,.5,.47,1)}
# para confirmar com o cliente
DUV = {'d1':(105,.47,.5,1),'d2':(118,.5,.4,1),'d3':(106,.5,.42,1),'d4':(76,.5,.6,1),'d5':(113,.5,.5,1),'d6':(85,.5,.62,.8),
 'd7':(89,.5,.6,.9),'d8':(100,.5,.55,1),'d9':(83,.5,.6,.95),'d10':(98,.5,.55,1),'d11':(88,.5,.42,1),'d12':(119,.5,.52,1),'d13':(74,.5,.5,1)}
if __name__=='__main__':
    for k,(i,cx,cy,s) in SITE.items():
        q = quad(abre(i),cx,cy,s)
        for n,ql in ((400,72),(800,74),(1400,76)):
            m = q if q.width<=n else q.resize((n,n), Image.LANCZOS)
            m.save(f'/home/claude/compadre/fotos_site/{k}-{n}.webp', 'WEBP', quality=ql, method=6)
        q.resize((640,640), Image.LANCZOS).save(f'/home/claude/compadre/sel/{k}.jpg', quality=86)
        print(k, q.size)
    for k,(i,cx,cy,s) in DUV.items():
        quad(abre(i),cx,cy,s).resize((640,640), Image.LANCZOS).save(f'/home/claude/compadre/sel/{k}.jpg', quality=86)
