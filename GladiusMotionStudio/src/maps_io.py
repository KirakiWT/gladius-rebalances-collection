"""Lossless texture handling and DDS export. Data maps never undergo gamma correction."""
import io
import struct
import tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageOps

def read_map(source, channel="RGBA", flip_green=False, reconstruct=False):
    with Image.open(source) as src:
        if max(src.size)>16384 or src.width*src.height>67108864:
            raise ValueError("Слишком большая карта. Максимум 64 Мп.")
        im=ImageOps.exif_transpose(src).convert("RGBA")
    r,g,b,a=im.split()
    if flip_green:
        g=ImageOps.invert(g)
    if reconstruct:
        # Positive Z for tangent-space two-channel normals
        def square(c):
            return c.point([round(255*((i-127.5)/127.5)**2) for i in range(256)])
        b=ImageChops.add(square(r),square(g)).point([round(127.5*(1+(1-i/255)**.5)) for i in range(256)])
    im=Image.merge("RGBA",(r,g,b,a))
    if channel in ("R","G","B","A"):
        return im.getchannel(channel)
    if channel not in ("RGB","RGBA"):
        raise ValueError("Канал должен быть RGB, RGBA, R, G, B или A")
    return im.convert(channel)

def pack_sic(red,green,blue):
    bands=[read_map(x,"RGB").convert("L") for x in (red,green,blue)]
    if len(set(i.size for i in bands))!=1:
        raise ValueError("Размеры трёх масок должны совпадать")
    return Image.merge("RGB",bands).convert("RGBA")

def mip(im,normal):
    size=tuple(max(1,n//2) for n in im.size)
    # Keep RGB and alpha independent, including under transparent texels.
    scaled=Image.merge("RGBA",[c.resize(size,Image.Resampling.BOX) for c in im.split()])
    if normal:
        import numpy as np
        arr=np.array(scaled)
        v=arr[:,:,:3].astype('float32')/127.5-1
        length=np.linalg.norm(v,axis=2,keepdims=True)
        v=np.where(length<.01,[0.,0.,1.],v/np.maximum(length,.01))
        arr[:,:,:3]=np.rint((v+1)*127.5).clip(0,255)
        scaled=Image.fromarray(arr)
    return scaled

def bc3_alpha(payload, image):
    """Refine the alpha half of BC3 blocks. Keep RGB as encoded by Pillow."""
    import numpy as np
    # Compare endpoint interpolation with the 6-step palette including 0/255.
    # Bounded batches avoid allocating a full-size palette for every texel.
    blocks=np.frombuffer(bytearray(payload),dtype=np.uint8).reshape(-1,16)
    alpha=np.asarray(image.getchannel('A'))
    h,w=alpha.shape
    alpha=np.pad(alpha,((0,-h%4),(0,-w%4)),mode='edge')
    width=alpha.shape[1]//4
    shifts=np.arange(16,dtype=np.uint64)*3
    for top in range(0,h,32):
        pixels=alpha[top:top+32].reshape(-1,4,width,4).transpose(0,2,1,3).reshape(-1,16).astype(np.int32)
        start=top//4*width
        dst=blocks[start:start+len(pixels)]
        lo=pixels.min(axis=1)
        hi=pixels.max(axis=1)
        best=np.full(len(pixels),2**30,dtype=np.int32)
        for steps in (7,5):
            if steps==7:
                a,b=hi,lo
            else:
                a=np.where(pixels==0,255,pixels).min(axis=1)
                b=np.where(pixels==255,0,pixels).max(axis=1)
                a,b=np.minimum(a,b),np.maximum(a,b)
            palette=[a,b]+[((steps-i)*a+i*b)//steps for i in range(1,steps)]
            if steps==5:palette.extend([np.zeros_like(a),np.full_like(a,255)])
            error=np.full_like(pixels,256)
            index=np.zeros_like(pixels,dtype=np.uint64)
            for i,level in enumerate(palette):
                diff=np.abs(pixels-level[:,None])
                index[diff<error]=i
                np.minimum(error,diff,out=error)
            score=(error*error).sum(axis=1)
            use=score<best
            # Preserve exact zero and full opacity even for isolated cutout edges.
            use &= ~(((pixels==0)|(pixels==255)) & (error!=0)).any(axis=1)
            best[use]=score[use]
            dst[use,0]=a[use]
            dst[use,1]=b[use]
            codes=(index[use]<<shifts).sum(axis=1).astype('<u8')
            dst[use,2:8]=codes.view(np.uint8).reshape(-1,8)[:,:6]
    return blocks.tobytes()

def save_map(image,dest,fmt="DDS",mips=True,normal=False):
    path=Path(dest)
    image=image.convert("RGBA")
    if fmt not in ("DDS","DXT5","DXT1","PNG","TGA"):
        raise ValueError("Неподдерживаемый формат")
    if fmt=="DXT1" and image.getchannel("A").getextrema()[0]!=255:
        raise ValueError("В текстуре есть прозрачность. Выберите DXT5 или DDS RGBA.")
    if fmt.startswith("DXT") and (image.width%4 or image.height%4):
        raise ValueError("Для DXT ширина и высота должны быть кратны 4")
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        temp=Path(f.name)
    try:
        if fmt in ("PNG","TGA"):
            image.save(temp,format=fmt)
        else:
            count=max(image.size).bit_length() if mips else 1
            with temp.open('wb') as out:
                for i in range(count):
                    stream=io.BytesIO()
                    image.save(stream,format="DDS",**({"pixel_format":fmt} if fmt!="DDS" else {}))
                    data=stream.getvalue()
                    if not i:
                        header=bytearray(data[:128])
                        if count>1:
                            struct.pack_into("<I",header,8,struct.unpack_from("<I",header,8)[0]|0x20000)
                            struct.pack_into("<I",header,28,count)
                            struct.pack_into("<I",header,108,0x401008)
                        if fmt!="DDS":
                            struct.pack_into("<I",header,20,len(data)-128)
                        out.write(header)
                    payload=data[128:]
                    if fmt=='DXT5' and image.getchannel('A').getextrema()[0]<255:
                        payload=bc3_alpha(payload,image)
                    out.write(payload)
                    if i+1<count:
                        image=mip(image,normal)
        with Image.open(temp) as check:
            check.load()
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)
