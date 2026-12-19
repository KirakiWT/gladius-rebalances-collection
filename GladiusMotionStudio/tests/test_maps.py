import sys,tempfile,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from textures import png,convert
from maps_io import *
with tempfile.TemporaryDirectory() as root:
    root=Path(root)
    src=root/'Карта с альфой.png'
    Image.new("RGBA",(64,32),(128,128,255,0)).save(src)
    assert read_map(src,flip_green=True,reconstruct=True).getpixel((0,0))==(128,127,255,0)
    assert 'rgb' in png({'Diffuse':src},'Diffuse')
    mask=root/'Alpha.png'
    Image.new('L',(64,32),127).save(mask)
    masked={'Diffuse':src,'Alpha':mask,'format':'DDS'}
    assert png(masked,'Diffuse')['alpha_range']==(127,127)
    convert(masked,root,'Mask')
    assert read_map(root/'MaskDiffuse.dds').getpixel((0,0))==(128,128,255,127)
    Image.new('L',(16,16),255).save(mask)
    try:png(masked,'Diffuse')
    except ValueError as exc:assert 'Alpha' in str(exc)
    else:raise AssertionError
    for fmt in ('PNG','TGA','DDS','DXT1','DXT5'):
        path=root/('тест.'+fmt.lower())
        im=read_map(src)
        if fmt=='DXT1':
            try:save_map(im,path,fmt)
            except ValueError:pass
            else:raise AssertionError
            im.putalpha(255)
        save_map(im,path,fmt,True,True)
        result=read_map(path)
        assert result.size==im.size
        if fmt in ('PNG','TGA','DDS'):assert im.tobytes()==result.tobytes()
        if fmt in ('DDS','DXT1','DXT5'):
            assert struct.unpack_from('<I',path.read_bytes(),28)[0]==7
            assert path.stat().st_size=={'DDS':11052,'DXT1':1512,'DXT5':2896}[fmt]
    cfg={'format':'DDS','pack':True}
    for k,i in zip('RGB',(42,80,252)):
        cfg[k]=root/(k+'.png')
        Image.new('L',(16,16),i).save(cfg[k])
    file=convert(cfg,root,'Test')[0]
    assert read_map(root/file).getpixel((0,0))==(51,80,252,255)
print('PASS: masks, normals, alpha, DDS mipmaps, DXT1/5, PNG, TGA')

with tempfile.TemporaryDirectory() as root:
    root=Path(root)
    src=root/'Diffuse.png'
    im=Image.new('RGBA',(16,16))
    im.putdata([(i,255-i,73,i) for i in range(256)])
    im.save(src)
    assert png({'Diffuse':src},'Diffuse')['alpha_range']==(0,255)
    for fmt in ('DDS','PNG','TGA','DXT1','DXT5'):
        warnings=[]
        name=convert({'format':fmt,'Diffuse':src},root,'Alpha',warnings)[0]
        dest=root/name
        out=read_map(dest)
        if fmt in ('DXT1','DXT5'):
            assert bool(warnings)==(fmt=='DXT1')
            assert dest.read_bytes()[84:88]==b'DXT5'
            err=ImageChops.difference(out.getchannel('A'),im.getchannel('A')).getextrema()[1]
            print(fmt,'maximum alpha error',err)
            assert err<=8
        else:
            assert out.tobytes()==im.tobytes()
        if fmt=='DDS':
            buf=dest.read_bytes()[128:]
            level=im
            while True:
                n=level.width*level.height*4
                assert Image.frombytes('RGBA',level.size,buf[:n],'raw','BGRA').getchannel('A').tobytes()==level.getchannel('A').tobytes()
                buf=buf[n:]
                if level.size==(1,1):break
                level=mip(level,False)
            assert not buf
    for v in (None,0,20,50,100):
        cfg={'SIC':src,'format':'DDS'}
        if v is not None:cfg['sic_min']=v
        path=root/convert(cfg,root,'Sic')[0]
        mapped=read_map(path)
        floor=51 if v is None else (v*255+50)//100
        assert list(mapped.getchannel('R').tobytes())==[max(i,floor) for i in range(256)]
        assert all(mapped.getchannel(k).tobytes()==im.getchannel(k).tobytes() for k in 'GBA')
        import base64
        preview=png(cfg,'SIC')
        assert read_map(io.BytesIO(base64.b64decode(preview['url'].split(',')[1]))).tobytes()==mapped.tobytes()
    pal=Image.new('P',(4,4))
    pal.putpalette([0,5,7,9,10,11,12,13,14])
    pal.putdata([0,1,2,1]*4)
    pal.save(src,transparency=bytes([0,128,255]))
    assert read_map(root/convert({'Diffuse':src,'format':'DDS'},root,'Pal')[0]).getchannel('A').tobytes()==bytes([0,128,255,128]*4)
print('PASS: SIC floor, PNG RGBA gradient and indexed PNG transparency, preview and mip alpha')
with tempfile.TemporaryDirectory() as root:
    root=Path(root)
    src=root/'D.png'
    for size in [(4,4),(12,36),(64,128)]:
        im=Image.new('RGBA',size)
        im.putdata([(44,77,99,[0,123,255,(j*17)%256][j%4]) for j in range(size[0]*size[1])])
        im.save(src)
        warnings=[]
        im.convert('RGB').save(root/'s.png')
        paths=convert({'format':'DXT1','Diffuse':src,'SIC':str(root/'s.png')},root,'Mixed',warnings)
        assert len(warnings)==1
        assert [(root/f).read_bytes()[84:88] for f in paths]==[b'DXT5',b'DXT1']
        a=read_map(root/paths[0]).getchannel('A').tobytes()
        assert set(a[::4])=={0} and set(a[2::4])=={255}
print('PASS: mixed DXT, alpha endpoints and partial mip blocks')

from textures import image
with tempfile.TemporaryDirectory() as root:
    src=Path(root)/'sic.png'
    im=Image.new('RGBA',(2,1),(200,10,90,120))
    im.putpixel((1,0),(40,30,220,12))
    im.save(src)
    cfg=dict(SIC=src,sic_gain=50,sic_min=20)
    out=image(cfg,'SIC')
    assert out.getpixel((0,0))==(100,10,90,120)
    assert out.getpixel((1,0))==(51,30,220,12)
    assert image(dict(cfg,sic_gain=100,sic_min=0),'SIC').tobytes()==im.tobytes()
    for bad in (-1,201,True):
        try:image(dict(cfg,sic_gain=bad),'SIC')
        except ValueError:pass
        else:raise AssertionError(bad)
