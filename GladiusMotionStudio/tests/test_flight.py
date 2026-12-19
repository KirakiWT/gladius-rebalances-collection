"""Real Blender regression: parent motion, wing deltas, phase and transition seams."""
import json, math, os, shutil, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

root=Path(__file__).resolve().parents[1]
blender=os.environ.get('GLADIUS_BLENDER') or shutil.which('blender')
rig="""import bpy as b, sys
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.object.armature_add(enter_editmode=True)
a=b.context.object
wing=a.data.edit_bones.new('Wing.L')
wing.head=(0,0,1)
wing.tail=(0,0,2)
wing.parent=a.data.edit_bones['Bone']
b.ops.object.mode_set(mode='OBJECT')
b.ops.mesh.primitive_cube_add()
obj=b.context.object
obj.name='Bird'
obj.parent=a
obj.modifiers.new('Skin','ARMATURE').object=a
for i,k in enumerate(['Bone','Wing.L']):
    obj.vertex_groups.new(name=k).add(list(range(i*4,i*4+4)),1.0,'REPLACE')
body=a.pose.bones['Bone']
wing=a.pose.bones['Wing.L']
wing.rotation_mode='XYZ'
ad=a.animation_data_create()
for name,keys in [('Idle',[(1,0,0),(21,0,0)]),('Fly',[(1,0,.2),(21,2,.2)]),
                  ('Flap',[(5,0,.3),(9,4,1.1),(13,0,.3)]),('Open',[(1,0,0),(7,0,1)])]:
    ad.action=None
    for frame,x,angle in keys:
        body.location.x=x
        body.keyframe_insert(data_path='location',frame=frame)
        wing.rotation_euler.z=angle
        wing.keyframe_insert(data_path='rotation_euler',frame=frame)
    ad.action.name=name
    ad.action.use_fake_user=True
    ad.action['fps']=30
b.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
"""

def make(tmp):
    source=tmp/'Bird.blend'
    script=tmp/'fixture.py'
    script.write_text(rig,encoding='utf8')
    subprocess.run([blender,'-b','--factory-startup','-Y','--python-exit-code','1','-P',str(script),'--',str(source)],check=True)
    return source

def main(tmp):
    source=make(tmp)
    preset=tmp/'bird.json'
    layer=dict(action='Flap',cycles=2,bones=['Wing.L'])
    cfg=dict(mesh='Bird',faction='Test',unit='Bird',clips=dict(
        Idle=dict(action='Idle'),Fly=dict(action='Fly',overlay=layer),
        Move=dict(action='Fly',speed=1.5,overlay=dict(layer,cycles=3)),
        Attack=dict(action='Fly',repeat=2,join=4,intro=4,outro=4,overlay=dict(layer,cycles=4)),
        Rest=dict(action='Idle',overlay=dict(layer,reference='rest',weight=.5)),
        Open=dict(action='Idle',overlay=dict(action='Open',seam=.2))),
        bridges=dict(FlyBegin={'from':'Idle','to':'Fly','frames':4},
                     FlyEnd={'from':'Fly','to':'Idle','frames':4}))
    def execute(fail=False):
        preset.write_text(json.dumps(cfg),encoding='utf8')
        ret=subprocess.run([sys.executable,str(root/'MotionStudio.pyz'),'export','--input',str(source),
                            '--preset',str(preset),'--out',str(tmp),'--blender',blender],capture_output=True,encoding='utf8')
        obj=json.loads(ret.stdout)
        assert bool(ret.returncode)==fail and obj['ok']!=fail,obj
        return obj.get('data',obj.get('error'))
    result=execute()
    clips=result['clips']
    assert [clips[k]['frames'] for k in cfg['clips']]==[21,21,14,50,21,21]
    assert clips['Attack']['overlay']['frames']==44
    assert result['validation']['seams']==6
    def track(k,bone='Wing.L'):
        folder=Path(result['folder'])/'Data/Video/Animations/Units/Test'
        return ET.parse(folder/('Bird'+k+'.xml')).find(f'bone[@name="{bone}"]')
    def angle(frame):return 2*math.acos(min(1,abs(float(frame.find('rotation').get('w')))))
    assert clips['Fly']['overlay']['bones']==['Wing.L']
    for i,fr in enumerate(track('Fly','Bone')):
        assert abs(float(fr.find('position').get('x'))-float(track('Fly')[i].find('position').get('x')))<.0001
    assert abs(float(track('Fly','Bone')[5].find('position').get('x')))<1
    for i in [0,5,10,15,20]:
        assert abs(angle(track('Fly')[i])-(1 if i%10 else .2))<.0001
    assert abs(angle(track('Rest')[5])-.55)<.0001
    assert abs(angle(track('Open')[16])-1)<.0001 and angle(track('Open')[-1])==0
    assert abs(angle(track('Move')[-1])-.2)<.0001
    assert all(len(track(k))==4 for k in cfg['bridges'])
    cfg['idle_variants']=[dict(action='Idle',overlay=layer)]
    result=execute()
    assert result['validation']['seams']==9 and len(track('Idle1'))==21
    cfg['clips']['Charge']=dict(action='Fly',intro=4,outro=4,intro_anchor='Idle',outro_anchor='Attack')
    cfg['clips']['Attack']['intro_anchor']='Charge'
    assert 'Цикл' in execute(True)
    cfg['clips']['Attack']['intro']=0
    result=execute()
    assert ['Charge',-1,'Attack',0] in result['links'] and ['Idle0',-1,'Charge',0] in result['links']
    for bad in [dict(cycles=0),dict(cycles=11),dict(cycles=1.5),dict(action='missing'),
                dict(bones=['missing']),dict(weight=2),dict(start=8,end=8)]:
        cfg['clips']['Fly']['overlay']=dict(layer,**bad)
        assert execute(True)
    print('PASS: additive wings, child mask, exact duration, FlyBegin/FlyEnd, overlaps and validation')

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as folder:main(Path(folder))
