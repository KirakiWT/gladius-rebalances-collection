from pathlib import Path
import tempfile,sys,io,base64
import numpy as np
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from textures import image,convert,png
from maps_io import read_map
with tempfile.TemporaryDirectory() as t:
    root=Path(t)
    src=root/'высота.png'
    y,x=np.indices((264,256))
    ramp=np.stack([x,y%256,x*0,255-x],axis=-1).astype('uint8')
    Image.fromarray(ramp).save(src)
    spec=dict(enabled=True,source='Diffuse',channel='R',strength=12,blur=0)
    cfg=dict(format='DDS',Diffuse=str(src),generate_normal=spec)
    def normal():return np.asarray(image(cfg,'Normal'))
    n=normal()
    assert (n[:,1:-1,0]<128).all() and (n[:,:,1]==128).all()
    assert (n[:,:,3]==255).all()
    assert np.allclose(np.linalg.norm(n[:,:,:3]/127.5-1,axis=2),1,atol=.008)
    spec['channel']='G'
    assert (normal()[1:254,:,1]>128).all()
    assert (normal()[127:130,:,1]==normal()[16,:,1]).all()
    cfg['flip']=True
    assert (normal()[1:254,:,1]<128).all()
    cfg['flip']=False
    spec['channel']='A'
    assert (normal()[:,1:-1,0]>128).all()
    spec.update(source='Height',invert=True,detail=.8,blur=1)
    cfg['Height']=cfg.pop('Diffuse')
    assert (normal()[:,30:220,0]<128).all()
    mask=root/'mask.png'
    Image.fromarray(np.where(x<128,0,255).astype('uint8')).save(mask)
    spec['mask']=str(mask)
    assert (normal()[:,:128]==[128,128,255,255]).all()
    assert convert(cfg,root,'Mage')==['MageNormal.dds']
    encoded=png(cfg,'Normal')['url'].split(',')[1]
    assert read_map(io.BytesIO(base64.b64decode(encoded))).tobytes()==read_map(root/'MageNormal.dds').tobytes()
    for dims in [(1,1),(3,128),(129,257)]:
        Image.new('L',dims,123).save(src)
        spec['mask']=''
        assert (normal()==[128,128,255,255]).all()
    for k,v in [('mask',str(mask)),('strength',-1),('blur',13),('detail',float('nan')),('channel','bad')]:
        old=spec.get(k)
        spec[k]=v
        try:normal()
        except ValueError:pass
        else:raise AssertionError(k)
        spec[k]=old
    print('PASS: Sobel normals, edge rows, sign, RGBA channels, detail, mask, validation, DDS and preview')
