"""Integration tests with procedural rig. Optional --ranger path exercises the sample preset."""
import argparse,sys,subprocess,tempfile,os,shutil,json
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--blender',default=os.getenv('GLADIUS_BLENDER') or shutil.which('blender'))
    parser.add_argument('--ranger')
    opt=parser.parse_args()
    if not opt.blender:parser.error('Use --blender')
    def run(*args,fail=False):
        cmd=[sys.executable,str(ROOT/'MotionStudio.pyz'),*map(str,args),'--blender',opt.blender]
        p=subprocess.run(cmd,capture_output=True,encoding='utf8')
        r=json.loads(p.stdout)
        assert bool(p.returncode)==fail and r['ok']!=fail,(p.stderr,r)
        return r.get('data',r.get('error'))
    with tempfile.TemporaryDirectory() as t:
        t=Path(t)
        if opt.ranger:
            source=Path(opt.ranger).resolve()
            data=run('scan','--input',source)
            assert any(o['name']=='Ranger' for o in data['meshes'])
            report=run('export','--input',source,'--out',t,'--preset',ROOT/'Pathfinder.json')
            assert report['clips']['Attack']['frames']==70 and report['validation']['seams']==6
            assert run('verify','--out',report['folder'])['ok']
            print('PASS: Pathfinder')
        source=t/'Проверка rig.blend'
        build=t/'make.py'
        build.write_text("""import bpy as b, sys
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.object.armature_add()
a=b.context.object
b.ops.mesh.primitive_cube_add()
obj=b.context.object
obj.name='RigTest'
obj.parent=a
mod=obj.modifiers.new('Skin','ARMATURE')
mod.object=a
obj.vertex_groups.new(name='Bone').add(list(range(8)),1.0,'REPLACE')
bone=a.pose.bones[0]
bone.rotation_mode='XYZ'
for name,val in [('Idle',0),('Run',1),('Fire',2)]:
    ad=a.animation_data_create()
    ad.action=None
    for i in [3,13]:
        bone.location.x=val+i/10
        bone.rotation_euler.z=val*.4
        bone.keyframe_insert(data_path='location',frame=i)
        bone.keyframe_insert(data_path='rotation_euler',frame=i)
    ad.action.name=name
    ad.action.use_fake_user=True
    ad.action['fps']=15.0
b.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
""",encoding='utf8')
        subprocess.run([opt.blender,'-b','--factory-startup','-Y','--python-exit-code','1','-P',str(build),'--',str(source)],check=True)
        signature=(source.stat().st_size,source.stat().st_mtime_ns)
        preset=t/'cfg.json'
        cfg=dict(mesh='RigTest',unit='Unit',faction='Test',scale=7,clips=dict(Idle=dict(action='Idle'),Move=dict(action='Run',speed=2),
            Attack=dict(action='Fire',start=5,end=10,repeat=2,intro=4,outro=4,join=4)),
            bridges=dict(MoveBegin={'from':'Idle','to':'Move'},MoveEnd={'from':'Move','to':'Idle'},
                         Custom={'from':'Attack','from_index':4,'to':'Move','to_index':2,'frames':6}))
        def execute(fail=False):
            preset.write_text(json.dumps(cfg),encoding='utf8')
            return run('export','--input',source,'--out',t,'--preset',preset,fail=fail)
        result=execute()
        assert [x['frames'] for x in result['clips'].values()]==[21,11,30,4,4,6],result
        folder=Path(result['folder'])
        val=run('verify','--out',folder)
        assert val['seams']==8 and val['triangles']==12
        def read(name):
            return ET.parse(folder/('Data/Video/Animations/Units/Test/Unit'+name+'.xml')).getroot()[0]
        def x(frame):return float(frame.find('position').get('x'))
        assert abs(x(read('Idle')[0])-2.1)<.001
        assert abs(x(read('Move')[-1])-16.1)<.001
        assert x(read('Attack')[3])==x(read('Attack')[16])
        assert x(read('MoveBegin')[0])==x(read('Idle')[-1])
        # Old preset keeps its unnumbered Idle. One extra variant produces Idle0 + Idle1.
        assert result['idle']['idleAnimationCount']==1
        assert (folder/'IdleAttributes.txt').read_text()=='idleAnimation="Units/Test/UnitIdle" idleAnimationCount="1" idleContinuously="1"\n'
        single=folder
        cfg['idle_variants']=[dict(action='Run'),dict(action='Fire',start=5,end=10,speed=2)]
        cfg['idle_blend']=5
        multi=execute()
        folder=Path(multi['folder'])
        idle=multi['idle']
        assert idle['keys']==['Idle0','Idle1','Idle2']
        assert idle['attributes']=='idleAnimation="Units/Test/UnitIdle" idleAnimationCount="3" idleContinuously="1"'
        assert sorted(f.stem for f in folder.rglob('UnitIdle*.xml'))==['UnitIdle0','UnitIdle1','UnitIdle2']
        assert run('verify','--out',folder)['seams']==13
        assert len(read('Idle0'))==25 and len(read('Idle1'))==29
        assert multi['clips']['Idle1']['starts'][0]['frame']==4
        for k in idle['keys']:
            for j in idle['keys']:
                assert x(read(k)[-1])==x(read(j)[0])
            assert x(read(k)[0])==x(read('MoveEnd')[-1])==x(read('Attack')[-1])
            assert x(read(k)[-1])==x(read('MoveBegin')[0])==x(read('Attack')[0])
        assert len(read('Attack'))==30
        bad=next(folder.rglob('UnitIdle2.xml'))
        tree=ET.parse(bad)
        tree.getroot()[0][0].find('position').set('x','777')
        tree.write(bad)
        assert 'Idle2' in run('verify','--out',folder,fail=True)
        cfg['idle_variants'].pop()
        cfg['idle_blend']=0
        raw=execute()
        assert raw['idle']['keys']==['Idle0','Idle1'] and raw['clips']['Idle1']['frames']==21
        cfg['clips']['Idle0']=dict(action='Idle')
        assert 'Idle0' in execute(True)
        del cfg['clips']['Idle0']
        del cfg['idle_variants'],cfg['idle_blend']
        folder=single
        print('PASS: 1/2/3 idle variants, all ordered pairs, Move, Attack, invalid seam and collisions')
        cfg['extra_bones']=['missing']
        assert 'missing' in execute(True)
        del cfg['extra_bones']
        cfg['clips']['Attack']['intro']=1
        assert '120' in execute(True)
        cfg['clips']['Attack']['intro']=4
        cfg['unit']='../bad'
        assert 'ID' in execute(True)
        assert signature==(source.stat().st_size,source.stat().st_mtime_ns)
        bad=folder/'Data/Video/Animations/Units/Test/UnitMoveBegin.xml'
        bad.write_text(bad.read_text().replace('frameRate="30"','frameRate="24"'))
        assert 'MoveBegin' in run('verify','--out',folder,fail=True)
        print('PASS: 15 → 30 FPS, ranges, scale, repeats, bridges, invalid presets and corrupted XML')
if __name__=='__main__':main()
