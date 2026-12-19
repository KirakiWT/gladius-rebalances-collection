import io,base64,re
from PIL import Image
from pathlib import Path
from maps_io import read_map,save_map,pack_sic

def auto_normal(cfg):
    return cfg.get('generate_normal',{}).get('enabled',False)

def image(cfg,key):
    if key=='Normal' and auto_normal(cfg):
        from normal_map import generate
        return generate(cfg)
    if key=='SIC' and cfg.get('pack'):
        im=pack_sic(*(cfg[c] for c in 'RGB'))
    else:
        normal=key=='Normal'
        im=read_map(cfg[key],flip_green=normal and cfg.get('flip'),reconstruct=normal and cfg.get('z'))
    if key=='Diffuse' and cfg.get('Alpha'):
        mask=read_map(cfg['Alpha'],'RGB').convert('L')
        if mask.size!=im.size:
            raise ValueError(f'Alpha {mask.size} и Diffuse {im.size} должны совпадать по размеру')
        im.putalpha(mask)
    if key=='SIC':
        percent=cfg.get('sic_min',20)
        if type(percent) is not int or not 0<=percent<=100:
            raise ValueError('Минимум блеска SIC должен быть целым числом от 0 до 100')
        floor=(255*percent+50)//100
        gain=cfg.get('sic_gain',100)
        if type(gain) is not int or not 0<=gain<=200:
            raise ValueError('Множитель SIC должен быть целым числом от 0 до 200')
        if floor or gain!=100:
            r,g,b,a=im.split()
            im=Image.merge('RGBA',(r.point([max(floor,min(255,(v*gain+50)//100)) for v in range(256)]),g,b,a))
    return im

def png(cfg,key):
    im=image(cfg,key)
    size=im.size
    def encode(layer):
        layer.thumbnail((2048,2048))
        f=io.BytesIO()
        layer.save(f,'PNG')
        return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
    data=dict(size=size,alpha_range=im.getchannel('A').getextrema())
    if im.getchannel('A').getextrema()[0]<255:
        data.update(rgb=encode(im.convert('RGB')),alpha=encode(im.getchannel('A')))
    data['url']=encode(im)
    return data

def convert(cfg,folder,unit,warnings=None):
    if cfg.get('Alpha') and not cfg.get('Diffuse') and not cfg.get('normal_only'):
        raise ValueError('Для маски Alpha нужна карта Diffuse')
    if not re.fullmatch('[A-Za-z][A-Za-z0-9_]*',unit):raise ValueError('Нужен ID модели латиницей')
    fmt=cfg['format']
    ext=fmt.lower() if fmt in ('TGA','PNG') else 'dds'
    results=[]
    selected=('Normal',) if cfg.get('normal_only') else ('Diffuse','Normal','SIC')
    for key in selected:
        if cfg.get(key) or (key=='Normal' and auto_normal(cfg)) or (key=='SIC' and cfg.get('pack')):
            im=image(cfg,key)
            dest=folder/(unit+key+'.'+ext)
            output=fmt
            if key=='Diffuse' and fmt=='DXT1' and im.getchannel('A').getextrema()[0]<255:
                output='DXT5'
                if warnings is not None:
                    warnings.append('Diffuse содержит прозрачность. Для этой карты выбран DXT5 вместо DXT1.')
            save_map(im,dest,output,cfg.get('mips',True),key=='Normal')
            results.append(dest.name)
    if not results:raise ValueError('Добавьте хотя бы одну карту')
    return results
