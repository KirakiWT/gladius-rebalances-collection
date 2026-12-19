"""Loopback API smoke test using the procedural rig from test_export."""
import os,sys,subprocess,tempfile,shutil,json
from urllib.request import Request,urlopen
from urllib.parse import urlsplit
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as folder:
    tmp=Path(folder)
    blender=shutil.which(os.environ.get('GLADIUS_BLENDER','blender'))
    assert blender
    source=tmp/'Модель тест.blend'
    script=tmp/'sample.py'
    fixture=(root/'tests/test_export.py').read_text(encoding='utf8').split('build.write_text("""')[1].split('"""')[0]
    # Saving in Edit Mode leaves UV layer data empty until the worker exits that mode.
    fixture=fixture.replace('b.ops.wm.save_as_mainfile(',"""b.context.view_layer.objects.active=obj
obj.select_set(True)
b.ops.object.mode_set(mode='EDIT')
b.ops.wm.save_as_mainfile(""")
    script.write_text(fixture,encoding='utf8')
    subprocess.run([blender,'-b','--factory-startup','-Y','--python-exit-code','1','-P',str(script),'--',str(source)],check=True)
    before=source.read_bytes()
    env=dict(os.environ,LOCALAPPDATA=str(tmp))
    proc=subprocess.Popen([sys.executable,str(root/'MotionStudio.pyz'),'--no-browser'],stdout=subprocess.PIPE,text=True,env=env)
    try:
        url=proc.stdout.readline().strip()
        def api(op,**args):
            req=Request(url,data=json.dumps(dict(op=op,**args)).encode(),headers={'Origin':'http://'+urlsplit(url).netloc,'X-GMS':'1'})
            res=json.load(urlopen(req,timeout=60))
            assert res['ok'],res
            return res['data']
        import re
        page=urlopen(url).read().decode('utf8')
        assert 'renderGL' in page
        ids=re.findall(r' id="([^"]+)"',page.split('<script>')[0])
        assert len(set(ids))==len(ids),'Duplicate HTML id'
        assert {'clipDetail','detail','strength','blur','three','two','dock','flies','flyFrames','flightTo'} <= set(ids)
        assert api('blender',path=str(Path(blender).parent))['found']
        assert str(source) in api('list',kind='file',path=folder)['files']
        assert api('scan',cfg={'input':str(source)})['meshes'][0]['name']=='RigTest'
        maps={'include':True,'format':'DXT5','mips':True}
        for key in ('Diffuse','Normal','SIC'):
            maps[key]=str(tmp/(key+'.png'))
            Image.new('RGB',(32,32),(128,128,255)).save(maps[key])
            assert api('png',cfg=maps,key=key)['size']==[32,32]
        assert len(api('nearby',path=maps['Diffuse']))==3
        assert len(api('convert',cfg=maps,out=folder,unit='Test')['files'])==3
        maps.pop('Normal')
        maps['generate_normal']=dict(enabled=True,strength=3,blur=1,channel='R')
        assert api('png',cfg=maps,key='Normal')['size']==[32,32]
        one=api('convert',cfg=dict(maps,normal_only=True),out=folder,unit='Test')
        assert one['files']==['TestNormal.dds']
        cfg=dict(input=str(source),mesh='RigTest',unit='Unit',faction='Test',scale=1,clips={'Idle':{'action':'Idle'}},textures=maps,out=folder)
        draft=api('draft',cfg=cfg)
        assert 'textures' not in draft
        for key in ('Idle','—'):
            data=api('preview',clip=key)
            assert len(data['uv'])==len(data['normals'])==36
            assert len(data['tracks'][0])==(1 if key=='—' else 21)
        cfg['clips']['Fly']=dict(action='Run',overlay=dict(action='Fire',cycles=2,bones=['Bone']))
        cfg['bridges']={'FlyBegin':{'from':'Idle','to':'Fly','frames':4},'FlyEnd':{'from':'Fly','to':'Idle','frames':4}}
        flight=api('draft',cfg=cfg)
        assert flight['clips']['Fly']['overlay']['frames']==21
        fly=api('preview',clip='Fly')['tracks'][0]
        begin=api('preview',clip='FlyBegin')['tracks'][0]
        end=api('preview',clip='FlyEnd')['tracks'][0]
        assert len(begin)==len(end)==4 and len(fly)==21
        assert begin[-1]==fly[0] and end[0]==fly[-1]
        cfg['idle_variants']=[dict(action='Run'),dict(action='Fire')]
        final=api('export',cfg=cfg)
        sequence=api('preview',clip='Все Idle')['tracks'][0]
        assert len(sequence)==sum(final['clips'][name]['frames'] for name in final['idle']['keys'])
        assert sequence[0]==sequence[-1]
        assert not Path(draft['folder']).exists()
        assert len(list(Path(final['folder']).rglob('*.dds')))==3
        assert source.read_bytes()==before
        api('stop');proc.wait(timeout=10)
        print('PASS: UI API, paths, preview, export and clean shutdown')
    finally:
        if proc.poll() is None:proc.terminate()
