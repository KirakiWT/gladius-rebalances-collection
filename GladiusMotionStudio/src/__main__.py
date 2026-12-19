"""Gladius Motion Studio • desktop launcher, localhost UI and JSON CLI."""
import argparse, sys, os, re, json, shutil, tempfile, subprocess, secrets, threading, time, glob
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import webbrowser,zipfile,math,xml.etree.ElementTree as ET

from desktop import pick,resolve,settings,listing,companions
deps=Path(sys.argv[0]).resolve().parent/('packages%d%d'%sys.version_info[:2])
if deps.exists():sys.path.insert(0,str(deps))

def maps():
    try:import textures
    except ImportError as e:raise ValueError('Модуль текстур требует Pillow. Закройте утилиту и запустите SetupTextures.cmd. '+str(e))
    return textures

def asset(name):
    if zipfile.is_zipfile(sys.argv[0]):
        with zipfile.ZipFile(sys.argv[0]) as z: return z.read(name)
    return Path(__file__).with_name(name).read_bytes()

def dump(obj):
    return json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)

def require(cond,msg):
    if not cond: raise ValueError(msg)

def validate(folder,report):
    root=Path(folder)/'Data'/'Video'
    rel=Path('Units')/report['faction']
    unit=report['unit']
    names=report['bones']
    def parse(path):
        require(path.resolve().is_relative_to(root.resolve()),'Invalid path')
        return ET.parse(path).getroot()
    def indexed(x,key,n):
        rows=x.findall(key)
        require(len(rows)==n and all(int(row.get('id'))==i for i,row in enumerate(rows)),key+': неверные индексы')
        return rows
    def vec(x,dim=3):
        q=tuple(float(x.get(k)) for k in 'xyzw'[:dim])
        require(all(math.isfinite(v) for v in q),'NaN/Inf')
        return q
    def skeleton(x):
        require([b.get('name') for b in indexed(x,'bone',len(names))]==names,'Скелет не совпадает')
    mesh=parse(root/'Meshes'/rel/(unit+'.xml'))
    require(mesh.tag=='mesh' and names and len(names)==len(set(names)),'Некорректная сетка')
    skeleton(mesh)
    nv=report['mesh']['vertices']
    nt=report['mesh']['triangles']
    for tag,n,d in [('vertex',nv,3),('normal',nt*3,3),('textureCoordinate',nt*3,2)]:
        for x in indexed(mesh,tag,n): vec(x,d)
    for tri in indexed(mesh,'face',nt):
        for k,n in [('vertex',nv),('textureCoordinate',nt*3),('normal',nt*3)]:
            indices=[int(q.get('id')) for q in tri.findall(k)]
            require(len(indices)==len(set(indices))==3 and min(indices)>=0 and max(indices)<n,'Некорректная грань')
    for w in indexed(mesh,'boneWeights',nv):
        require(all(0<=int(x.get('id'))<len(names) and float(x.get('weight'))>0 for x in w)
                and abs(sum(float(x.get('weight')) for x in w)-1)<.0001,'Некорректные веса')
    idle=report.get('idle')
    if idle:
        n=idle['idleAnimationCount']
        require(type(n)==int and 0<n<=len(report['clips']),'Неверный idleAnimationCount')
        expected=['Idle'] if n==1 else ['Idle'+str(i) for i in range(n)]
        base=(rel/(unit+'Idle')).as_posix()
        require(idle['keys']==expected and idle['idleAnimation']==base,'Неверный набор Idle')
        for key in expected:
            require(report['clips'].get(key,{}).get('resource')==(rel/(unit+key)).as_posix(),'Неверный ресурс '+key)
        if idle['blend']:
            for key in expected:
                require([key,-1,'Idle0',0] in report['links'] and
                        (key=='Idle0' or ['Idle0',0,key,0] in report['links']),'Не проверен стык '+key)
    links=report['links']
    wanted={(k,i) for a,b,c,d in links for k,i in [(a,b),(c,d)]}
    edges={}
    for key,meta in report['clips'].items():
        x=parse(root/'Animations'/rel/(unit+key+'.xml'))
        n=meta['frames']
        require(x.tag=='animation' and x.get('frameRate')=='30' and int(x.get('frames'))==n and n>0,key+': заголовок')
        skeleton(x)
        for bone in x:
            for frame in indexed(bone,'frame',n):
                vec(frame.find('position'));vec(frame.find('scale'))
                require(abs(sum(t*t for t in vec(frame.find('rotation'),4))-1)<.0001,key+': поворот')
        for k,i in wanted:
            if k==key: edges[k,i]=[[tuple(el.attrib.items()) for el in bone[i]] for bone in x]
    for a,b,c,d in links:
        require(edges[a,b]==edges[c,d],f'Разрыв позы {a} → {c}')
    return dict(ok=True,clips=len(report['clips']),bones=len(names),seams=len(links),triangles=nt)

def blender(value=None):
    if not value and not os.getenv("GLADIUS_BLENDER") and settings.is_file():
        saved=resolve(settings.read_text(encoding='utf8'))
        if Path(saved).is_file():return saved
    if value or os.getenv('GLADIUS_BLENDER'):
        path=value or os.environ['GLADIUS_BLENDER']
        return resolve(path)
    return blender_detect()

def blender_detect():
    paths=[]
    for base in ('ProgramFiles','LOCALAPPDATA'):
        if os.getenv(base):
            for prefix in ('','Programs/'):
                paths.extend(glob.glob(str(Path(os.environ[base])/prefix/'Blender Foundation'/'Blender *'/'blender.exe')))
    return shutil.which('blender') or (sorted(paths)[-1] if paths else '/Applications/Blender.app/Contents/MacOS/Blender')

def run(op,cfg,exe):
    if op=='textures':
        require(cfg.get('out','').strip(),'Укажите --out')
        base=Path(cfg['out']).expanduser().resolve()
        base.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base) as tmp:
            stage=Path(tmp)/'maps'
            warnings=[]
            files=maps().convert(cfg['textures'],stage,cfg['unit'],warnings)
            out=base/('Textures_'+time.strftime('%Y%m%d_%H%M%S_')+secrets.token_hex(3))
            stage.rename(out)
            return dict(folder=str(out),files=files,warnings=warnings)
    if op=='verify':
        folder=Path(cfg['out'])
        return validate(folder,json.loads((folder/'report.json').read_text(encoding='utf8')))
    src=Path(cfg['input'].strip().strip(chr(34))).expanduser().resolve()
    require(src.is_file() and src.suffix.lower()=='.blend','Выберите существующий .blend')
    require(Path(exe).is_file(),'Blender не найден. Задайте GLADIUS_BLENDER или --blender.')
    base=None
    if op=='export':
        require(cfg.get('out','').strip(),'Выберите папку экспорта')
        base=Path(cfg['out'].strip().strip(chr(34))).expanduser().resolve()
        base.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base,prefix='gms-') as tmp:
        tmp=Path(tmp);script=tmp/'engine.py';req=tmp/'request.json';reply=tmp/'result.json';stage=tmp/'export'
        script.write_bytes(asset('engine.py'))
        req.write_text(dump(dict(op=op,config=cfg,temp=str(stage))),encoding='utf8')
        args=[str(exe),'--background','--factory-startup','--disable-autoexec',str(src),'--python-exit-code','1','--python',str(script),'--',str(req),str(reply)]
        proc=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf8',errors='replace',timeout=3600)
        data=json.loads(reply.read_text(encoding='utf8')) if reply.exists() else {}
        require(data and not proc.returncode and 'error' not in data,data.get('error') or proc.stdout[-2000:] or 'Blender exited')
        if op=='scan': return data
        data['validation']=validate(stage,data)
        out=base/(cfg['unit']+time.strftime('_%Y%m%d_%H%M%S_')+secrets.token_hex(2))
        if cfg.get('textures',{}).get('include'):
            data['textures']=maps().convert(cfg['textures'],stage/'Data/Video/Textures/Units'/cfg['faction'],cfg['unit'],data['warnings'])
        if data.get('idle'):
            idle=data['idle']
            attrs=' '.join(f'{k}="{idle[k]}"' for k in ('idleAnimation','idleAnimationCount','idleContinuously'))
            idle['attributes']=attrs
            (stage/'IdleAttributes.txt').write_text(attrs+'\n',encoding='utf8')
        data['folder']=str(out)
        (stage/'report.json').write_text(dump(data),encoding='utf8')
        (stage/'preset.json').write_text(dump({k:v for k,v in cfg.items() if k not in ('out','input')}),encoding='utf8')
        stage.rename(out)
        return data

def preview(report,clip):
    if clip=='Все Idle' and report and report.get('idle'):
        keys=report['idle']['keys']
        data=preview(report,keys[0])
        for key in keys[1:]:
            other=preview(report,key)
            for track,extra in zip(data['tracks'],other['tracks']):
                track.extend(extra)
        return data
    require(report and (clip in report['clips'] or clip=='—'),'Сначала выполните экспорт')
    root=Path(report['folder'])/'Data'/'Video'
    rel=Path('Units')/report['faction']
    mesh=ET.parse(root/'Meshes'/rel/(report['unit']+'.xml')).getroot()
    anim=[] if clip=='—' else ET.parse(root/'Animations'/rel/(report['unit']+clip+'.xml')).getroot()
    def vec(x,axis='xyz'):
        return [float(x.get(k)) for k in axis]
    return dict(uv=[vec(v,'xy') for v in mesh.findall('textureCoordinate')],
                normals=[vec(v) for v in mesh.findall('normal')],
                vertices=[vec(v) for v in mesh.findall('vertex')],
                faces=[[int(x.get('id')) for x in f.findall('vertex')] for f in mesh.findall('face')],
                weights=[[[int(x.get('id')),float(x.get('weight'))] for x in w] for w in mesh.findall('boneWeights')],
                pivots=[vec(b.find('position')) for b in mesh.findall('bone')],
                tracks=[[vec(f[0])+vec(f[1],'xyzw')+vec(f[2]) for f in b] for b in anim] or [[[0,0,0,0,0,0,1,1,1,1]] for _ in mesh.findall("bone")])

def serve(exe,no_browser):
    token=secrets.token_urlsafe(28)
    lock=threading.Lock()
    latest={}
    cache=tempfile.TemporaryDirectory(prefix='gms-preview-')
    state={'exe':exe}
    def status():
        try:maps();available=True
        except ValueError:available=False
        return dict(exe=state['exe'],found=Path(state['exe']).is_file(),maps=available,windows=os.name=='nt')
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send(self,mime,buf):
            self.send_response(200)
            self.send_header('Content-Type',mime+'; charset=utf-8')
            self.send_header('Content-Length',str(len(buf)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Frame-Options','DENY')
            self.send_header('Referrer-Policy','no-referrer')
            self.end_headers();self.wfile.write(buf)
        def do_GET(self):
            if self.headers.get('Host')!=host or self.path!='/'+token:
                return self.send_error(404)
            self.send('text/html',asset('ui.html').replace(b'/*VIEWER*/',asset('viewer.js')))
        def do_POST(self):
            if (self.headers.get('Host')!=host or self.headers.get('Origin')!=url
                or self.path!='/'+token or self.headers.get('X-GMS')!='1'):
                return self.send_error(403)
            try:
                size=int(self.headers.get('Content-Length','0'))
                require(0<size<=2000000,'Размер запроса')
                req=json.loads(self.rfile.read(size));op=req['op']
                if op=='pick':data=pick(req['kind'])
                elif op=='preview':
                    with lock: data=preview(latest,req['clip'])
                elif op=='status':data=status()
                elif op=='nearby':data=companions(req['path'])
                elif op=='list':data=listing(req['path'],req['kind'])
                elif op=='blender':
                    path=resolve(req['path']) if req['path'] else blender_detect()
                    require(Path(path).is_file() and Path(path).name.lower() in ('blender.exe','blender'),'Выберите папку с blender.exe или сам файл Blender')
                    probe=subprocess.run([path,'--version'],capture_output=True,timeout=20)
                    require(probe.returncode==0 and b'Blender' in probe.stdout,'Не удалось запустить Blender')
                    settings.parent.mkdir(exist_ok=True,parents=True)
                    settings.write_text(path,encoding='utf8')
                    state['exe']=path
                    data=status()
                elif op=='png':
                    with lock:data=maps().png(req['cfg'],req['key'])
                elif op=='convert':
                    require(req['out'].strip(),'Выберите папку вывода в разделе экспорта')
                    with lock:data=run('textures',dict(out=req['out'],textures=req['cfg'],unit=req['unit']),None)
                elif op=='stop':
                    threading.Thread(target=self.server.shutdown,daemon=True).start();data=True
                else:
                    require(op in ['scan','export','draft'],'Unknown request')
                    with lock:
                        cfg=req['cfg']
                        if op=='draft':
                            cfg['out']=cache.name
                            cfg.pop('textures',None)
                        data=run('export' if op=='draft' else op,cfg,state['exe'])
                        if op!='scan':
                            old=latest.get('folder')
                            latest.clear();latest.update(data)
                            if old and Path(old).parent==Path(cache.name):shutil.rmtree(old,ignore_errors=True)
                res={'ok':True,'data':data}
            except Exception as e:res={'ok':False,'error':str(e)}
            self.send('application/json',dump(res).encode())
    with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
        host='127.0.0.1:'+str(server.server_port);url='http://'+host
        link=url+'/'+token
        print(link,flush=True)
        if not no_browser:webbrowser.open(link)
        try:server.serve_forever()
        finally:cache.cleanup()

def main():
    parser=argparse.ArgumentParser(description='Gladius Motion Studio')
    parser.add_argument('op',nargs='?',default='ui',choices=['ui','scan','export','verify','textures'])
    parser.add_argument('--blender');parser.add_argument('--no-browser',action='store_true')
    parser.add_argument('--input');parser.add_argument('--preset');parser.add_argument('--out')
    args=parser.parse_args()
    exe=blender(args.blender)
    if args.op=='ui':return serve(exe,args.no_browser)
    cfg=json.loads(Path(args.preset).read_text(encoding='utf-8-sig')) if args.preset else {}
    if args.input:cfg['input']=args.input
    if args.out:cfg['out']=args.out
    for key,value in cfg.get('textures',{}).items():
        if isinstance(value,str) and value.startswith('@model/'):
            require(cfg.get('input'),'Для путей @model/ нужен --input с файлом .blend')
            cfg['textures'][key]=str(Path(cfg['input']).resolve().parent/value[7:])
    require(args.op not in ('export','textures') or args.preset,'Укажите --preset')
    print(dump({'ok':True,'data':run(args.op,cfg,exe)}))

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    try:main()
    except KeyboardInterrupt:pass
    except Exception as err:
        print(dump(dict(ok=False,error=str(err) or repr(err))))
        sys.exit(1)
