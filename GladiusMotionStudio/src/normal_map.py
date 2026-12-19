"""Generate tangent-space normals from an 8-bit height source, in bounded row batches."""
import math
from PIL import Image, ImageFilter
from maps_io import read_map

def generate(cfg):
    import numpy as np
    spec=cfg['generate_normal']
    def number(key,default,lo,hi):
        v=spec.get(key,default)
        if type(v) not in (int,float) or not math.isfinite(v) or not lo<=v<=hi:
            raise ValueError(f'{key} · допустимый диапазон {lo}–{hi}')
        return v
    source=spec.get('source','Diffuse')
    if source not in ('Diffuse','Height') or not cfg.get(source):
        raise ValueError('Укажите Diffuse или отдельную карту высот для генерации Normal.')
    channel=spec.get('channel','L')
    if channel not in ('L','R','G','B','A'):
        raise ValueError('Канал высоты · L, R, G, B или A')
    strength=number('strength',3,0,20)*(-1 if spec.get('invert') else 1)
    blur=number('blur',1,0,12)
    detail=number('detail',0,0,2)
    src=read_map(cfg[source])
    height=src.convert('L') if channel=='L' else src.getchannel(channel)
    mask=None
    if spec.get('mask'):
        mask=read_map(spec['mask']).convert('L')
        if mask.size!=src.size:raise ValueError('Маска рельефа и источник высоты должны иметь один размер.')
    w,h=src.size
    del src
    if blur:height=height.filter(ImageFilter.GaussianBlur(blur))
    broad=height.filter(ImageFilter.GaussianBlur(3)) if detail else None
    result=Image.new('RGBA',(w,h))
    for top in range(0,h,128):
        bottom=min(top+128,h)
        region=(0,max(top-1,0),w,min(bottom+1,h))
        a=np.asarray(height.crop(region),dtype=np.float32)
        if detail:a+=detail*(a-np.asarray(broad.crop(region),dtype=np.float32))
        a=np.pad(a,((int(top==0),int(bottom==h)),(1,1)),mode='edge')
        # Sobel / 8. Image rows point down and Blender UV +V points up.
        dx=a[:,2:]-a[:,:-2]
        dy=a[2:,:]-a[:-2,:]
        x=-(dx[:-2]+2*dx[1:-1]+dx[2:])
        y=dy[:,:-2]+2*dy[:,1:-1]+dy[:,2:]
        scale=strength/(8*255)
        if mask is not None:
            scale=scale*np.asarray(mask.crop((0,top,w,bottom)),dtype=np.float32)/255
        x*=scale
        y*=scale
        z=127.5/np.sqrt(1+x*x+y*y)
        pixels=np.empty((bottom-top,w,4),dtype=np.uint8)
        for i,v in enumerate((x*z,y*z,z)):
            pixels[:,:,i]=np.clip(np.rint(v+127.5),0,255)
        if cfg.get('flip'):pixels[:,:,1]=255-pixels[:,:,1]
        pixels[:,:,3]=255
        result.paste(Image.fromarray(pixels),(0,top))
    return result
