"""Blender worker. Never save the input scene. One rig and one skinned mesh per export."""
import bpy
import sys
import json
import math
import re
import traceback
import xml.etree.ElementTree as ET
from pathlib import Path
from mathutils import Matrix
from xml.sax.saxutils import quoteattr

scene = bpy.context.scene
view = bpy.context.view_layer
scenefps = scene.render.fps / scene.render.fps_base
TURN = Matrix(((0,-1,0),(1,0,0),(0,0,1)))

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def number(v, lo, hi, title, integer=False):
    check(type(v) in (float,int) and math.isfinite(v) and lo <= v <= hi
          and (not integer or int(v)==v), f'{title}: {lo} … {hi}')
    return int(v) if integer else float(v)

def rate(act):
    value = act.get('fps', scenefps)
    return float(value) if isinstance(value,(int,float)) and value>0 else scenefps

def scan():
    meshes=[]
    for o in scene.objects:
        if o.type!='MESH':
            continue
        a=o.find_armature()
        meshes.append(dict(name=o.name, rig=a.name if a else '', vertices=len(o.data.vertices),
                           uv=[x.name for x in o.data.uv_layers], bones=[x.name for x in a.data.bones] if a else []))
    actions=[dict(name=x.name, start=float(x.frame_range[0]),end=float(x.frame_range[1]),
                  fps=round(rate(x),5),slots=[s.identifier for s in getattr(x,'slots',[])])
             for x in bpy.data.actions]
    return dict(blender=bpy.app.version_string,meshes=meshes,actions=actions,scene_fps=scenefps)

def coords(tag, values, attrs=''):
    check(all(math.isfinite(x) for x in values),'NaN / Inf: '+tag)
    return '<'+tag+attrs+''.join(f' {k}="{v:.6f}"' for k,v in zip('xyzw',values))+'/>'

def transform(matrix, rest, factor):
    basis = matrix.to_3x3() @ TURN
    pos = matrix.translation
    scale = basis.to_scale()
    if rest is not None:
        base=rest.to_3x3() @ TURN
        pos=pos-rest.translation
        scale=[x/y for x,y in zip(scale,base.to_scale())]
        basis=basis @ base.inverted()
    q=basis.to_quaternion().normalized()
    return [coords('position',pos*factor),coords('rotation',(q.x,q.y,q.z,q.w)),coords('scale',scale)]

def header(f):
    f.write('<?xml version="1.0" encoding="utf-8"?>\n')

def write_mesh(path,obj,uvname,names,rest,factor,world):
    data=obj.data
    uv=data.uv_layers.get(uvname) if uvname else data.uv_layers.active
    check(uv is not None,'У сетки нет выбранной UV-развёртки')
    # Edit meshes can expose a UV layer with no readable corner values.
    count=len(data.loops)
    check(not data.is_editmode, f'{obj.name}: выйдите из Edit Mode и сохраните копию модели')
    check(len(uv.uv)==count, f'{obj.name} / {uv.name}: UV-координат {len(uv.uv)} из {count}. Проверьте развёртку в Blender')
    data.calc_loop_triangles()
    faces=[tuple(x.loops) for x in data.loop_triangles]
    check(faces and data.vertices,'Пустая сетка')
    lookup={g.index:names.index(g.name) for g in obj.vertex_groups if g.name in names}
    normalmat=world.to_3x3().inverted().transposed()
    if world.to_3x3().determinant()<0:
        faces=[tuple(reversed(x)) for x in faces]
    loops=[i for tri in faces for i in tri]
    normals=data.corner_normals
    check(len(normals)==count, f'{obj.name}: нормалей {len(normals)} из {count}. Проверьте сетку в Blender')
    with path.open('w',encoding='utf8',newline='\n') as f:
        header(f)
        def line(s): f.write(s+'\n')
        line('<mesh>')
        for i,k in enumerate(names):
            line(f'\t<bone id="{i}" name={quoteattr(k)}>')
            for s in transform(rest[k],None,factor): line('\t\t'+s)
            line('\t</bone>')
        for v in data.vertices:
            line('\t'+coords('vertex',(world@v.co)*factor,f' id="{v.index}"'))
        for i,l in enumerate(loops):
            line('\t'+coords('textureCoordinate',uv.uv[l].vector,f' id="{i}"'))
        for i,l in enumerate(loops):
            n=(normalmat@normals[l].vector).normalized()
            check(n.length>.99,f'Нулевая нормаль, угол {l}')
            line('\t'+coords('normal',n,f' id="{i}"'))
        for v in data.vertices:
            w=sorted((lookup[g.group],g.weight) for g in v.groups if g.group in lookup and g.weight>=.001)
            check(w,f'Вершина {v.index} без веса кости')
            total=sum(x for _,x in w)
            line(f'\t<boneWeights id="{v.index}">')
            for j,x in w: line(f'\t\t<bone id="{j}" weight="{x/total:.6f}"/>')
            line('\t</boneWeights>')
        for i,tri in enumerate(faces):
            line(f'\t<face id="{i}">')
            for l in tri: line(f'\t\t<vertex id="{data.loops[l].vertex_index}"/>')
            for tag in ('textureCoordinate','normal'):
                for j in range(3): line(f'\t\t<{tag} id="{3*i+j}"/>')
            line('\t</face>')
        line('</mesh>')
    return dict(vertices=len(data.vertices),triangles=len(faces),uv=uv.name)

def safe(name):
    check(isinstance(name,str) and re.fullmatch('[A-Za-z][A-Za-z0-9_]{0,62}',name)
          and not re.fullmatch('CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]',name,re.I),f'Недопустимый ID: {name}')
    return name

def export(cfg, root):
    unit=safe(cfg['unit'])
    faction=safe(cfg['faction'])
    scale=number(cfg.get('scale',1),.0001,10000,'Scale')
    obj=scene.objects.get(cfg['mesh'])
    check(obj and obj.type=='MESH','Не найдена сетка '+cfg['mesh'])
    arm=obj.find_armature()
    check(arm is not None,'Для сетки нужен Armature')
    ad=arm.animation_data_create()
    check(not ad.use_tweak_mode,'Выйдите из режима NLA Tweak')
    ad.use_nla=False
    ad.action=None
    arm.data.pose_position='POSE'
    arm.hide_set(False)
    arm.hide_viewport=False
    order=[]
    def visit(b):
        order.append(b.name)
        for c in b.children: visit(c)
    for b in arm.data.bones:
        if not b.parent: visit(b)
    parent={b.name:b.parent.name if b.parent else None for b in arm.data.bones}
    selected={g.name for g in obj.vertex_groups}&set(order)
    extra=set(cfg.get('extra_bones',[]))
    check(extra<=set(order),'Нет костей: '+', '.join(sorted(extra-set(order))))
    names=sorted(selected|extra,key=lambda s:(s.lower(),s))
    check(names,'Нет групп весов для скелета')
    view.update()
    world=arm.matrix_world.copy()
    rest={k:world@arm.data.bones[k].matrix_local for k in names}
    warnings=[]
    if any(m.type!='ARMATURE' and m.show_viewport for m in obj.modifiers):
        warnings.append('Экспортируется базовая сетка без модификаторов. Примените нужные модификаторы заранее.')
    if len(obj.data.materials)>1: warnings.append('Сетка имеет несколько материалов. Для игры подготовьте один атлас.')
    if obj.data.shape_keys: warnings.append('Ключи формы не экспортируются.')
    if len(names)>64: warnings.append('Более 64 костей. Проверьте лимит костей в своей сборке игры.')
    rel=Path('Units')/faction
    meshes=root/'Data/Video/Meshes'/rel
    anim=root/'Data/Video/Animations'/rel
    for p in (meshes,anim): p.mkdir(parents=True,exist_ok=True)
    stats=write_mesh(meshes/(unit+'.xml'),obj,cfg.get('uv',''),names,rest,scale,obj.matrix_world.copy())
    clips={}
    info={}
    links=[]
    ids=set()
    curve=cfg.get('curve','smooth')
    check(curve in ('smooth','linear'),'curve: smooth / linear')
    def reserve(key):
        safe(key)
        check(key.lower() not in ids,'Повторяется клип '+key)
        ids.add(key.lower())
    def blend(a,b,t):
        if curve=='smooth': t=t*t*(3-2*t)
        return {k:a[k].lerp(b[k],t) for k in order}
    def between(a,b,n):
        return [blend(a,b,i/(n-1)) for i in range(1,n-1)]
    def frames_n(n):
        number(n,0,120,'Transition frames',True)
        check(n!=1,'Переход задаётся 0 или 2–120 кадрами')
        return int(n)
    variants=cfg.get('idle_variants',[])
    check(isinstance(variants,list),'idle_variants должен быть массивом')
    sources=dict(cfg['clips'])
    idle_keys=['Idle'] if 'Idle' in sources else []
    if variants:
        check(idle_keys,'Для вариантов нужен основной клип Idle')
        for k in (*sources,*cfg.get('bridges',{})):
            check(not re.fullmatch(r'Idle[0-9]+',k,re.I),'Имя занято системой Idle: '+k)
        for i,spec in enumerate(variants,1):
            check(isinstance(spec,dict) and spec.get('action'),f'Выберите Action для Idle{i}')
            key='Idle'+str(i)
            idle_keys.append(key)
            sources[key]=spec
        for key in idle_keys:
            check(not any(sources[key].get(k) for k in ('intro','outro')),
                  'Для группы Idle используйте общий стык вместо входа и выхода: '+key)
    scene.render.fps=30
    scene.render.fps_base=1
    def bind_action(key,s):
        action=bpy.data.actions.get(s['action'])
        check(action is not None,'Action: '+s['action'])
        ad.action=None
        for p in arm.pose.bones: p.matrix_basis=Matrix.Identity(4)
        arm.matrix_world=world
        ad.action=action
        if hasattr(action,'slots') and len(action.slots):
            slot=s.get('slot','')
            match=[q for q in action.slots if q.identifier==slot] if slot else [q for q in action.slots if q.target_id_type=='OBJECT']
            check(match, 'Не найден слот '+key+' / '+slot)
            ad.action_slot=match[0]
            if len(match)>1: warnings.append(key+' → '+match[0].identifier+' (первый слот объекта)')
        start=number(s.get('start',float(action.frame_range[0])),-1000000,1000000,'Start')
        end=number(s.get('end',float(action.frame_range[1])),start,1000000,'End')
        return action,start,end

    def pose_at(t):
        scene.frame_set(math.floor(t),subframe=t-math.floor(t))
        view.update()
        # Accumulate and add deltas in parent space, never in mesh/world space.
        mats={k:arm.matrix_world@arm.pose.bones[k].matrix for k in order}
        return {k:mats[parent[k]].inverted()@v if parent[k] else v for k,v in mats.items()}

    def overlay(key,frames,layer):
        title=key+' · наложение'
        check(isinstance(layer,dict) and isinstance(layer.get('action'),str) and layer['action'],
              title+': выберите дополнительный Action')
        action,start,end=bind_action(title,layer)
        check(end>start,title+': нужен диапазон минимум из двух разных поз по времени')
        cycles=number(layer.get('cycles',1),1,100,title+' · циклы',True)
        weight=number(layer.get('weight',1),0,1,title+' · вес')
        seam=number(layer.get('seam',.1),0,.5,title+' · доля стыка')
        reference=layer.get('reference','first')
        check(reference in ('first','rest'),title+': reference = first / rest')
        mask=layer.get('bones',[])
        check(isinstance(mask,list) and all(isinstance(k,str) for k in mask),title+': bones должен быть списком имён')
        check(set(mask)<=set(order),title+': нет костей '+', '.join(sorted(set(mask)-set(order))))
        targets=list(dict.fromkeys(mask or order))
        steps=len(frames)-1
        check(steps>=2*cycles,title+': слишком много циклов для '+str(len(frames))+' кадров. Уменьшите число циклов или скорость основы.')
        if steps<5*cycles:warnings.append(title+': меньше пяти интервалов на цикл, возможны рывки.')
        first,last=pose_at(start),pose_at(end)
        def differs(a,b):
            return any(abs(x-y)>1e-5 for ra,rb in zip(a,b) for x,y in zip(ra,rb))
        if not any(differs(first[k],last[k]) for k in targets):
            seam=0
        elif not seam:
            warnings.append(title+': края различаются, включите сглаживание стыка.')
        # Use local bind transforms for rest-relative Actions. First-frame deltas
        # also support clips imported with an arbitrary static offset.
        origin=first
        if reference=='rest':
            bind={k:world@arm.data.bones[k].matrix_local for k in order}
            origin={k:bind[parent[k]].inverted()@bind[k] if parent[k] else bind[k] for k in targets}
        refs={k:origin[k].decompose() for k in targets}
        for k,(_,_,sc) in refs.items():
            check(min(map(abs,sc))>1e-8,title+': нулевой масштаб '+k)
        changed=set()
        for i,base in enumerate(frames):
            # Integer remainder avoids drift at exact cycle boundaries, including
            # the last sample. No extra keys, even for fractional cycle lengths.
            phase=((i*cycles)%steps)/steps
            if phase==0:
                sample=first
            elif phase>1-seam:
                sample=blend(last,first,(phase-1+seam)/seam)
            else:
                sample=pose_at(start+(end-start)*phase/(1-seam))
            for k in targets:
                if not weight or not differs(sample[k],origin[k]):continue
                p0,q0,s0=refs[k]
                p1,q1,s1=sample[k].decompose()
                p,q,sc=base[k].decompose()
                p+=(p1-p0)*weight
                q=q@(q0.inverted()@q0.slerp(q1,weight))
                for j in range(3):sc[j]*=1+weight*(s1[j]/s0[j]-1)
                base[k]=Matrix.LocRotScale(p,q.normalized(),sc)
                changed.add(k)
        if weight and not changed:warnings.append(title+': нет движения на выбранных костях. Проверьте маску, слот и число циклов.')
        return dict(action=action.name,source_range=[start,end],cycles=cycles,
                    weight=weight,reference=reference,seam=seam,frames=len(frames),
                    bones=sorted(changed))

    for key,s in sources.items():
        reserve(key)
        action,start,end=bind_action(key,s)
        fps=number(s.get('fps',rate(action)),.1,1000,'FPS')
        speed=number(s.get('speed',1),.01,100,'Speed')
        count=number(s.get('repeat',1),1,100,'Repeat',True)
        join=frames_n(s.get('join',0))
        steps=max(1,round((end-start)*30/fps/speed)) if start!=end else 0
        check((steps+1)*count+max(0,join-2)*(count-1)<=12000,'Слишком длинный клип '+key)
        raw=[]
        for i in range(steps+1):
            t=start+(end-start)*i/max(steps,1)
            raw.append(pose_at(t))
        samples=list(raw)
        for _ in range(count-1):
            samples.extend(between(raw[-1],raw[0],join))
            samples.extend(raw)
        clips[key]=samples
        info[key]=dict(action=action.name,source_range=[start,end],source_fps=fps,repeat=count,body_frames=len(raw))
        if 'overlay' in s:
            # Repeated poses must not share mutable dictionaries.
            samples=[dict(frame) for frame in samples]
            clips[key]=samples
            info[key]['overlay']=overlay(key,samples,s['overlay'])
        lead=max(0,frames_n(s.get('intro',0))-1)
        stride=len(raw)+max(0,join-2)
        info[key]['starts']=[dict(frame=lead+j*stride,seconds=round((lead+j*stride)/30,6)) for j in range(count)]
    # All variants meet at the same pose before attack anchors and bridges are sampled.
    seam=frames_n(cfg.get('idle_blend',5)) if variants else 0
    if variants and seam:
        anchor=clips['Idle'][0]
        for key in idle_keys:
            body=clips[key]
            def same(pose):
                return all(pose[k]==anchor[k] for k in order)
            prefix=[] if same(body[0]) else [anchor]+between(anchor,body[0],seam)
            suffix=[] if same(body[-1]) else between(body[-1],anchor,seam)+[anchor]
            if not prefix:body[0]=anchor
            if not suffix:body[-1]=anchor
            clips[key]=prefix+body+suffix
            for hit in info[key]['starts']:
                hit['frame']+=len(prefix)
                hit['seconds']=round(hit['frame']/30,6)
            info[key].update(idle_in=len(prefix),idle_out=len(suffix))
            links.append([key,-1,'Idle',0])
            if key!='Idle':links.append(['Idle',0,key,0])
    elif variants:
        warnings.append('Стык Idle выключен. Совпадение крайних поз вариантов не гарантируется.')
    # Resolve each end separately, independent of JSON order. The opposite
    # end of an anchor can itself be a transition (Idle -> Charge -> Attack).
    def endpoint(key,index,seen):
        check((key,index) not in seen,'Цикл переходов у '+key+' — оставьте переход только с одной стороны стыка')
        s=sources[key]
        side='intro' if index==0 else 'outro'
        if not s.get(side):return clips[key][index]
        ref=s.get(side+'_anchor',s.get('anchor','Idle'))
        check(ref in clips and ref!=key,'Проверьте опорный клип '+key+' / '+side+': '+str(ref))
        return endpoint(ref,-1-index,seen|{(key,index)})
    for key,s in cfg['clips'].items():
        intro,outro=frames_n(s.get('intro',0)),frames_n(s.get('outro',0))
        if not (intro or outro):continue
        a=clips[key]
        if intro:
            start=endpoint(key,0,set())
            a=[start]+between(start,a[0],intro)+a
            links.append([s.get('intro_anchor',s.get('anchor','Idle')),-1,key,0])
        if outro:
            end=endpoint(key,-1,set())
            a+=between(a[-1],end,outro)+[end]
            links.append([key,-1,s.get('outro_anchor',s.get('anchor','Idle')),0])
        clips[key]=a
        info[key]['body_start_seconds']=round(max(0,intro-1)/30,6)
    for key,s in cfg.get('bridges',{}).items():
        reserve(key)
        left,right=s['from'],s['to']
        check(left in clips and right in clips,'Проверьте клипы для '+key)
        n=frames_n(s.get('frames',4))
        check(n>=2,'Переход должен иметь хотя бы 2 кадра')
        li,ri=s.get('from_index',-1),s.get('to_index',0)
        first,last=clips[left][li],clips[right][ri]
        clips[key]=[first]+between(first,last,n)+[last]
        links.extend([[left,li,key,0],[key,-1,right,ri]])
        info[key]=dict(bridge=[left,right])
    if variants:
        def exported(k):return 'Idle0' if k=='Idle' else k
        clips={exported(k):v for k,v in clips.items()}
        info={exported(k):v for k,v in info.items()}
        for meta in info.values():
            if 'bridge' in meta:meta['bridge']=list(map(exported,meta['bridge']))
        links=[[exported(a),i,exported(b),j] for a,i,b,j in links]
        idle_keys=list(map(exported,idle_keys))
    idle=None
    if idle_keys:
        idle=dict(idleAnimation=(rel/(unit+'Idle')).as_posix(),idleAnimationCount=len(idle_keys),
                  idleContinuously=1,keys=idle_keys,blend=seam)
    for key,frames in clips.items():
        print('EXPORT',key,len(frames),flush=True)
        tracks={k:[] for k in names}
        for frame in frames:
            absolute={}
            for k in order:
                absolute[k]=absolute[parent[k]]@frame[k] if parent[k] else frame[k]
            for k in names:
                tracks[k].append(transform(absolute[k],rest[k],scale))
        with (anim/(unit+key+'.xml')).open('w',encoding='utf8',newline='\n') as f:
            header(f)
            f.write(f'<animation version="0.9" frames="{len(frames)}" frameRate="30">\n')
            for i,k in enumerate(names):
                f.write(f'\t<bone id="{i}" name={quoteattr(k)}>\n')
                for j,parts in enumerate(tracks[k]):
                    f.write(f'\t\t<frame id="{j}">\n')
                    for line in parts: f.write('\t\t\t'+line+'\n')
                    f.write('\t\t</frame>\n')
                f.write('\t</bone>\n')
            f.write('</animation>\n')
        info[key].update(frames=len(frames),seconds=round(len(frames)/30,5),resource=(rel/(unit+key)).as_posix())
    return dict(unit=unit,faction=faction,scale=scale,bones=names,mesh=stats,clips=info,idle=idle,links=links,warnings=warnings,blender=bpy.app.version_string)

if __name__=='__main__':
    reqpath,reply=sys.argv[sys.argv.index('--')+1:]
    try:
        job=json.loads(Path(reqpath).read_text(encoding='utf8'))
        # Flush the edit mesh only in this disposable Blender process.
        if bpy.context.edit_object is not None:
            check(bpy.ops.object.mode_set.poll() and 'FINISHED' in bpy.ops.object.mode_set(mode='OBJECT'),
                  'Не удалось выйти из Edit Mode. Сохраните копию в Object Mode')
            view.update()
        result=scan() if job['op']=='scan' else export(job['config'],Path(job['temp']))
        Path(reply).write_text(json.dumps(result,ensure_ascii=False),encoding='utf8')
    except Exception as e:
        traceback.print_exc()
        Path(reply).write_text(json.dumps({'error':str(e) or repr(e)}),encoding='utf8')
        raise
