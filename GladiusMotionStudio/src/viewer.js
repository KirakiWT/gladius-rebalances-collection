let timer, windows=false, pitch=.15, cache=[], revision=0, loading=0;
function notice(message,bad=false){
 clearTimeout(timer);const box=$('notice');box.textContent=message;box.className=bad?'bad':'';box.hidden=false;
 timer=setTimeout(()=>box.hidden=true,bad?9500:3400)
}
const clean=id=>$(id).value.trim().replace(/^"|"$/g,'');
function localPicker(kind,path){
 return new Promise(resolve=>{
  let dialog=$('picker'),here='',seq=0;
  function close(value){dialog.close();resolve(value)}
  async function visit(path){
   let job=++seq;
   try{
    let res=await request('list',{kind,path});if(job!==seq)return;
    $('location').value=here=res.path;$('up').onclick=()=>visit(res.parent);clear($('entries'));
    $('choose').disabled=!here;
    for(let folder of [true,false])for(let item of folder?res.dirs:res.files){
     let btn=mk('button',(folder?'▸  ':'     ')+(item.split(/[\\/]/).pop()||item));
     btn.onclick=()=>folder?visit(item):close(item);$('entries').append(btn)
    }
   }catch(e){$('entries').textContent=e.message}
  }
  $('drives').hidden=!windows;$('drives').onclick=()=>visit('@drives');
  $('choose').hidden=kind!=='dir';$('choose').onclick=()=>close(here);
  $('cancel').onclick=()=>close('');dialog.oncancel=()=>resolve('');
  $('go').onclick=()=>visit(clean('location'));
  $('location').onkeydown=e=>{if(e.key==='Enter')$('go').click()};
  clear($('entries'));dialog.showModal();visit(path)
 })
}
async function browse(target,kind){
 let p;
 if(!$('internal').checked){
  try{p=await request('pick',{kind})}catch(e){$('internal').checked=true}
 }
 if(p===undefined)p=await localPicker(kind,clean(target));
 if(p){$(target).value=p;$(target).dispatchEvent(new Event('change',{bubbles:true}))}
}
function statusInfo(d){
 windows=d.windows;$('exe').value=d.found?d.exe:'';
 $('engine').textContent=d.found?'● Blender найден':'Настроить Blender';$('engine').title=d.exe;
 $('setup').open=!d.found;
 $('mapstate').textContent=d.maps?'PNG · TGA · DDS':'Запустите SetupTextures.cmd и перезапустите программу';
 $('mapstate').className=d.maps?'badge':'bad'
}
$('engine').onclick=()=>$('setup').open=!$('setup').open;
bind('blFolder',()=>browse('exe','dir'));bind('blFile',()=>browse('exe','exe'));
for(let k of ['apply','detect'])bind(k,async()=>{
 let d=await request('blender',{path:k==='apply'?clean('exe'):''});statusInfo(d);notice('Blender проверен · '+d.exe)
});
request('status').then(statusInfo).catch(e=>notice(e.message,true));
const keys=['Diffuse','Normal','SIC'], masks=['R','G','B'], images={};
for(let id of ['Diffuse','Alpha','Normal','SIC',...masks]){
 let row=mk('div');row.className='row';let ip=mk('input');ip.id=id;ip.placeholder=({Alpha:'Чёрно-белая маска (необязательно)',Diffuse:'Основной цвет',Normal:'Нормали',SIC:'Блеск, свечение, команда',R:'Блеск',G:'Свечение',B:'Цвет команды'})[id];
 ip.setAttribute('aria-label',id);let btn=mk('button','Обзор…');btn.id='b'+id;
 let x=mk('button','×');x.title='Убрать карту';x.onclick=()=>{ip.value='';ip.onchange();refresh()};
 row.append(mk('span',id),ip,btn,x);$(!masks.includes(id)?'slots':'masks').append(row);
 bind(btn.id,()=>browse(id,'map'));
 ip.onchange=()=>{let layer=id==='Alpha'?'Diffuse':keys.includes(id)?id:'SIC';if(layer==='Diffuse')$('channel').value='RGBA';$('layer').value=layer;loadLayer(layer);
 if(!model)tab3d(false);
 if(id==='Diffuse'&&$('generate').checked&&$('heightSource').value==='Diffuse')loadLayer('Normal')}
}
function mapConfig(){
 let cfg={format:$('format').value,sic_min:+$('sicMin').value,sic_gain:+$('sicGain').value,generate_normal:genConfig(),Height:clean('Height')};
 for(let k of ['Diffuse','Alpha','Normal','SIC',...masks])cfg[k]=clean(k);
 for(let k of ['pack','mips','flip','z','include'])cfg[k]=$(k).checked;
 return cfg
}
function sicLabel(){
 const v=+$('sicMin').value;$('gainValue').textContent=$('sicGain').value+'%';
 $('sicValue').textContent=v+'% · '+Math.round(v*255/100)+'/255'
}
function updateSIC(){
 sicLabel();$('layer').value='SIC';invalidate();draw();
 if(!$('two').hidden)flat()
}
for(let id of ['sicMin','sicGain'])$(id).oninput=updateSIC;
$('sicRaw').onclick=()=>{$('sicMin').value=0;$('sicGain').value=100;updateSIC();refresh()};
function alphaInfo(){
 const item=images.Diffuse;
 let msg='';
 if(item){
  const [lo,hi]=item.range;
  msg='Diffuse · A '+lo+'–'+hi+' / 255';
  if(lo<255)msg+=['DXT1','DXT5'].includes($('format').value)?
    ($('format').value==='DXT1'?' · Автозамена на DXT5 только для Diffuse.':'')+' Сжатие альфы с потерями. Для точных значений выберите DDS RGBA.':
    ' · Альфа сохраняется без потерь.';
  else msg+=' · Полностью непрозрачная карта.'
 }
 $('alphaInfo').textContent=msg
}
$('format').onchange=alphaInfo;
function restoreMaps(cfg){
 restoreGen(cfg);
 $('sicGain').value=cfg.sic_gain??100;$('sicMin').value=cfg.sic_min??20;sicLabel();
 for(let k of ['Diffuse','Alpha','Normal','SIC',...masks])$(k).value=cfg[k]||'';
 for(let k of ['pack','mips','flip','z','include'])$(k).checked=!!(cfg[k]??(k==='mips'));
 $('format').value=cfg.format||'DDS';reload()
}
const loads={};
function tab3d(flag){
 $('two').hidden=flag;$('three').hidden=!flag;
 $('modelTab').setAttribute('aria-pressed',String(flag));$('mapTab').setAttribute('aria-pressed',String(!flag));
 if(flag)draw();else flat()
}
$('mapTab').onclick=()=>tab3d(false);$('modelTab').onclick=()=>tab3d(true);
$('expand').onclick=()=>{
 const big=$('dock').classList.toggle('big');
 $('expand').textContent=big?'Свернуть':'Развернуть';$('dock').scrollTop=0
};
document.addEventListener('keydown',e=>{
 if($('picker').open)return;
 if(e.key==='Escape'&&$('dock').classList.contains('big'))$('expand').click();
 if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();$('draft').click()}
});
const knobs=['strength','blur','detail'];
const reliefPresets={soft:[1.5,2,0],standard:[3,1,0],sharp:[5,.5,.5]};
function genConfig(){
 return {enabled:$('generate').checked,source:$('heightSource').value,channel:$('heightChannel').value,
  strength:+$('strength').value,blur:+$('blur').value,detail:+$('detail').value,invert:$('invert').checked,mask:clean('maskPath')}
}
function genLabels(){
 let c=genConfig();
 $('genOptions').hidden=!c.enabled;$('heightRow').hidden=c.source!=='Height';
 $('Normal').parentNode.hidden=c.enabled;$('z').disabled=c.enabled;
 for(let k of knobs)$(k+'V').textContent=c[k]+(k==='blur'?' px':'');
 for(let [k,values] of Object.entries(reliefPresets))$(k).setAttribute('aria-pressed',String(values.every((v,i)=>c[knobs[i]]===v)))
}
function restoreGen(cfg){
 const c=cfg.generate_normal||{};
 $('generate').checked=!!c.enabled;$('invert').checked=!!c.invert;
 $('Height').value=cfg.Height||'';$('maskPath').value=c.mask||'';
 $('heightSource').value=c.source||'Diffuse';$('heightChannel').value=c.channel||'L';
 knobs.forEach((k,i)=>$(k).value=c[k]??reliefPresets.standard[i]);
 genLabels()
}
let genTimer,normalJob=null,rerun=false;
function scheduleNormal(){
 genLabels();$('layer').value='Normal';$('channel').value='RGB';
 if(!model)tab3d(false);
 clearTimeout(genTimer);loads.Normal=++loading;
 $('normalState').textContent='Обновление…';
 genTimer=setTimeout(()=>loadLayer('Normal'),240)
}
for(let id of knobs)$(id).oninput=scheduleNormal;
for(let id of ['generate','heightSource','heightChannel','Height','maskPath','invert'])$(id).onchange=scheduleNormal;
for(let [id,vals] of Object.entries(reliefPresets))$(id).onclick=()=>{
 knobs.forEach((k,i)=>$(k).value=vals[i]);scheduleNormal();refresh()
};
bind('browseHeight',()=>browse('Height','map'));bind('browseMask',()=>browse('maskPath','map'));
$('clearMask').onclick=()=>{$('maskPath').value='';scheduleNormal();refresh()};
function loadLayer(key){
 if(key!=='Normal')return fetchLayer(key);
 clearTimeout(genTimer);
 if(normalJob){rerun=true;loads.Normal=++loading;return normalJob}
 normalJob=(async()=>{do{rerun=false;await fetchLayer(key)}while(rerun)})().finally(()=>normalJob=null);
 return normalJob
}

async function fetchLayer(key){
 let cfg=mapConfig(),id=loads[key]=++loading;
 let generated=key==='Normal'&&cfg.generate_normal.enabled;
 let ready=generated?cfg[cfg.generate_normal.source]:key==='SIC'&&cfg.pack?masks.every(k=>cfg[k]):cfg[key];
 if(key==='Normal')$('normalState').textContent=generated?(ready?'Расчёт…':'Выберите источник высоты'):'Из файла';
 if(!ready){delete images[key];alphaInfo();invalidate();flat();draw();return}
 try{
  if(key==='SIC'){cfg.sic_min=0;cfg.sic_gain=100}
  let res=await request('png',{key,cfg}),im=new Image();im.src=res.url;await im.decode();
  let item={im,size:res.size,range:res.alpha_range};
  for(let k of ['rgb','alpha'])if(res[k]){item[k]=new Image();item[k].src=res[k];await item[k].decode()}
  if(loads[key]!==id)return;
  images[key]=item;if(generated)$('normalState').textContent='Готово · '+res.size.join(' × ');alphaInfo();invalidate();flat();draw()
 }catch(e){if(loads[key]===id){delete images[key];if(generated)$('normalState').textContent='Ошибка';alphaInfo();invalidate();flat();draw();notice(key+' · '+e.message,true)}}
}
function reload(){return Promise.all(keys.map(loadLayer))}
bind('refreshMaps',reload);
bind('nearby',async()=>{
 const found=await request('nearby',{path:keys.map(clean).find(Boolean)||clean('input')});
 let changed=0;
 for(let k of keys)if(!clean(k)&&found[k]){$(k).value=found[k];changed++}
 $('layer').value=keys.find(k=>clean(k))||'Diffuse';refresh();
 if(!model)tab3d(false);notice(changed?'Добавлено карт · '+changed:'Новых совпадений нет');await reload()
});
bind('wipe',()=>{restoreGen({});for(let k of ['Diffuse','Alpha','Normal','SIC',...masks])$(k).value='';$('include').checked=$('pack').checked=false;refresh();return reload()});
for(let id of ['flip','z','pack'])$(id).onchange=()=>{let k=id==='pack'?'SIC':'Normal';$('layer').value=k;loadLayer(k)};
$('layer').onchange=$('channel').onchange=flat;
$('flat').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('flat').requestFullscreen();
function flat(){
 let item=images[$('layer').value],can=$('flat'),ctx=can.getContext('2d'),ch=$('channel').value;
 ctx.clearRect(0,0,can.width,can.height);$('dims').textContent='Выберите карту';
 if(!item)return;
 let {im,size}=item;can.width=im.width;can.height=im.height;
 $('dims').textContent=size.join(' × ')+'  ·  '+ch;
 // Use WebGL for the model. A separate RGB source preserves colors below zero alpha.
 ctx.drawImage(ch==='RGBA'?im:item.rgb||im,0,0);
 if($('layer').value==='SIC'&&['RGB','RGBA','R'].includes(ch)){
  const data=ctx.getImageData(0,0,can.width,can.height),v=data.data,m=Math.round(255*+$('sicMin').value/100),g=+$('sicGain').value;
  for(let i=0;i<v.length;i+=4)v[i]=Math.max(m,Math.round(v[i]*g/100));
  ctx.putImageData(data,0,0)
 }
 if(ch.length===1){
  let pixels=ctx.getImageData(0,0,can.width,can.height),v=pixels.data,j='RGBA'.indexOf(ch);
  if(ch==='A'&&item.alpha){ctx.drawImage(item.alpha,0,0);return}
  for(let i=0;i<v.length;i+=4){v[i]=v[i+1]=v[i+2]=v[i+j];v[i+3]=255}
  ctx.putImageData(pixels,0,0)
 }
}
for(let action of ['convert','normalOnly'])bind(action,async()=>{
 if(action==='normalOnly'&&!$('generate').checked&&!clean('Normal'))throw Error('Выберите Normal или включите генерацию.');
 if(!clean('out'))await browse('out','dir');if(!clean('out'))return;
 $('mapResult').textContent='Конвертация…';
 try{
 let r=await request('convert',{cfg:{...mapConfig(),normal_only:action==='normalOnly'},unit:clean('unit'),out:clean('out')});
 $('mapResult').textContent=r.files.join(', ')+' · '+r.folder+' '+r.warnings.join(' ');notice(r.warnings.join(' ')||'Карты сохранены')
 }catch(e){$('mapResult').textContent=e.message;throw e}
});
document.addEventListener('change',refresh);defaults();display();
let canvas=$('pose'),gl=canvas.getContext('webgl2',{preserveDrawingBuffer:true,alpha:false});
let renderGL;
try{if(gl){
 const program=gl.createProgram();
 function shader(type,src){
  let s=gl.createShader(type);gl.shaderSource(s,'#version 300 es\n'+src);gl.compileShader(s);
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
  gl.attachShader(program,s)
 }
 shader(gl.VERTEX_SHADER, 'precision highp float; layout(location=0) in vec3 p;layout(location=1) in vec3 n;layout(location=2) in vec2 uv;out vec2 st;out vec3 P,N;uniform vec4 camera;uniform float tilt;void main(){float c=cos(camera.x),s=sin(camera.x),a=cos(tilt),b=sin(tilt);mat3 rot=mat3(-s,-b*c,a*c,c,-b*s,a*s,0.,a,b);P=rot*(p-vec3(0.,0.,camera.y));N=rot*n;st=uv;gl_Position=vec4(P.xy*camera.zw,-P.z*camera.w*.01,1.);}');
 shader(gl.FRAGMENT_SHADER, [
 'precision highp float;in vec2 st;in vec3 P,N;out vec4 outColor;uniform sampler2D diffuse,norm,sic;uniform vec3 team;uniform int mode;uniform float lightAngle;uniform bool relief,highlights,useAlpha;uniform int passId;uniform int lighting;uniform vec2 sicAdjust;',
 'void main(){vec4 texel=texture(diffuse,st);vec3 base=texel.rgb;float opacity=useAlpha?texel.a:1.;if(mode==9){outColor=vec4(vec3(texel.a),1.);return;}if(opacity<=0.||(passId==0&&opacity<1.)||(passId==1&&opacity>=1.))discard;vec3 nm=texture(norm,st).rgb;vec3 m=texture(sic,st).rgb;vec3 n=normalize(N);m.r=clamp(m.r*sicAdjust.x,sicAdjust.y,1.);',
 'vec3 x=dFdx(P),y=dFdy(P);vec2 u=dFdx(st),v=dFdy(st);float det=u.x*v.y-v.x*u.y;',
 'if(abs(det)>1e-12 && (mode==0||mode==8) && relief){vec3 T=(x*v.y-y*u.y)/det;T=normalize(T-n*dot(n,T));vec3 B=cross(n,T);B*=sign(dot(B,(y*u.x-x*v.x)/det));n=normalize(mat3(T,B,n)*(nm*2.-1.));}',
 'vec3 L=normalize(vec3(cos(lightAngle),sin(lightAngle),.85));vec3 V=vec3(0.,0.,1.);',
 'float d=max(dot(n,L),0.);float nh=max(dot(n,normalize(L+V)),0.);',
 'vec3 paint=base*mix(vec3(1.),team,m.b);float r=highlights?m.r:0.;',
 'vec3 spec=vec3(r*pow(nh,28.)*.75);vec3 col=paint*(.45+.72*d)+spec+base*m.g;',
 'if(lighting!=2){',
 'vec3 tint=lighting==0?vec3(1.,.80,1.14):vec3(1.);',
 'vec3 sky=lighting==0?vec3(.21,.17,.27):vec3(.32);',
 'float edge=pow(1.-clamp(dot(n,V),0.,1.),3.);',
 'float key=pow(nh,24.)*.84+pow(nh,5.)*.16;',
 'float env=.018+.06*max(n.y,0.)+.055*edge;',
 'vec3 fill=normalize(vec3(cos(lightAngle+1.04),sin(lightAngle+1.04),1.18));',
 'float bounce=pow(max(dot(n,normalize(fill+V)),0.),42.)*max(dot(n,fill),0.);',
 'vec3 light=tint*(key*1.75*d+env+1.7*bounce)*pow(r,1.65);',
 'spec=pow(light,vec3(1./2.2));',
 'vec3 albedo=pow(paint,vec3(2.2));vec3 illumination=sky+tint*d*.95;',
 'col=pow(albedo*illumination+light+pow(base,vec3(2.2))*m.g,vec3(1./2.2));}',
 'if(mode==8)col=spec;',
 'if(mode==1)col=base;if(mode==2)col=nm;if(mode==3)col=m;if(mode==4)col=vec3(m.r);if(mode==5)col=vec3(m.g);if(mode==6)col=vec3(m.b);if(mode==7)col=vec3(.69,.75,.8)*(.45+.72*d);outColor=vec4(col,opacity);}'].join('\n'));
 gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
 gl.useProgram(program);gl.enable(gl.DEPTH_TEST);gl.clearColor(.061,.086,.11,1);
 const loc=name=>gl.getUniformLocation(program,name),buffer=gl.createBuffer();
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
 for(let i=0;i<3;i++){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,i===2?2:3,gl.FLOAT,false,32,i*12)}
 let textures=keys.map((key,i)=>{
  gl.uniform1i(loc(['diffuse','norm','sic'][i]),i);return {tex:gl.createTexture(),src:null}
 });
 gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);
 renderGL=(d,fr)=>{
  gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  textures.forEach((t,i)=>{
   let item=images[keys[i]],src=i===0&&($('useAlpha').checked||$('mode').selectedIndex===9)?item?.im:item?.rgb||item?.im;
   if(t.src===src)return;
   gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t.tex);
   if(src)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);
   else gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([[182,194,205,255],[128,128,255,255],[0,0,0,255]][i]));
   gl.generateMipmap(gl.TEXTURE_2D);t.src=src
  });
  let pts=transformFrame(d,fr),data=d.data??=new Float32Array(d.normals.length*8),k=0;
  for(let face of d.faces)for(let vi of face){
   let [x,y,z]=d.normals[k],a=0,b=0,c=0;
   for(let [j,f] of d.weights[vi]){
    let m=d.mats[j],u=x/m[15],v=y/m[16],q=z/m[17];
    a+=f*(u*m[6]+v*m[7]+q*m[8]);b+=f*(u*m[9]+v*m[10]+q*m[11]);c+=f*(u*m[12]+v*m[13]+q*m[14])
   }
   data.set(pts[vi],k*8);data.set([a,b,c],k*8+3);data.set(d.uv[k],k*8+6);k++
  }
  gl.uniform4f(loc('camera'),angle,d.z,zoom*d.fit/480,zoom*d.fit/360);
  gl.uniform1f(loc('lightAngle'),+$('lightAngle').value*Math.PI/180);
  gl.uniform2f(loc('sicAdjust'),+$('sicGain').value/100,images.SIC?Math.round(255*+$('sicMin').value/100)/255:0);
  gl.uniform1i(loc('lighting'),$('lighting').selectedIndex);
  gl.uniform1i(loc('highlights'),$('useShine').checked?1:0);
  gl.uniform1i(loc('relief'),$('useNormals').checked?1:0);
  gl.uniform1f(loc('tilt'),pitch);gl.uniform1i(loc('mode'),$('mode').selectedIndex);
  gl.uniform3fv(loc('team'),$('team').value.slice(1).match(/../g).map(x=>parseInt(x,16)/255));
  gl.bufferData(gl.ARRAY_BUFFER,data,gl.DYNAMIC_DRAW);gl.uniform1i(loc('useAlpha'),$('useAlpha').checked);
  gl.uniform1i(loc('passId'),0);gl.drawArrays(gl.TRIANGLES,0,k);
  if($('useAlpha').checked&&images.Diffuse?.alpha&&$('mode').selectedIndex!==9){
   gl.depthMask(false);gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
   gl.uniform1i(loc('passId'),1);gl.drawArrays(gl.TRIANGLES,0,k);
   gl.disable(gl.BLEND);gl.depthMask(true)
  }
 }
}
}catch(e){
 let replacement=canvas.cloneNode();canvas.replaceWith(replacement);
 for(let k of ['onpointerdown','onpointermove','onwheel'])replacement[k]=canvas[k];
 canvas=replacement;gl=null;notice('Ошибка WebGL · '+e.message,true)
}
function invalidate(){
 revision++;for(let frame of cache)frame?.close();cache=[];$('renderInfo').textContent=gl?'':'WebGL 2 недоступен. Просмотр без текстур.'
}
function draw(){
 if(!model)return;
 let fr=+$('frame').value;
 $('counter').textContent=fr+' / '+$('frame').max+' · '+(fr/30).toFixed(3)+' с';
 let still=$('still');
 if(cache[fr]){still.hidden=false;canvas.style.display='none';still.getContext('2d').drawImage(cache[fr],0,0,960,720);return}
 still.hidden=true;canvas.style.display='';if(gl)renderGL(model,fr);else fallback()
}
const still=mk('canvas');still.id='still';still.width=canvas.width;still.height=canvas.height;still.hidden=true;
still.style.cssText=canvas.style.cssText;canvas.after(still);
still.onpointerdown=e=>still.setPointerCapture(e.pointerId);still.onpointermove=canvas.onpointermove;still.onwheel=canvas.onwheel;
$('reset').onclick=()=>{pitch=.15;angle=-.62;zoom=1;invalidate();draw()};
$('gameView').onclick=()=>{angle=1.65;pitch=.69;zoom=.88;$('lighting').selectedIndex=0;$('mode').selectedIndex=0;$('lightAngle').value=145;invalidate();draw()};
$('useAlpha').onchange=$('lighting').onchange=$('useShine').onchange=$('useNormals').onchange=$('lightAngle').oninput=$('mode').onchange=$('team').oninput=()=>{invalidate();draw()};
$('snapshot').onclick=()=>{if(model){let a=mk('a');a.download=clean('unit')+'_'+$('previewClip').value+'_'+$('frame').value+'.png';a.href=(still.hidden?canvas:still).toDataURL();a.click()}};
bind('render',async()=>{
 if(!model)return;
 toggle(false);invalidate();let run=revision,prev=$('frame').value,count=+$('frame').max+1;
 if(count>240)throw Error('Для пререндера выберите до 240 кадров. Длинные клипы можно смотреть кнопкой Старт.');
 try{
  for(let i=0;i<count;i++){
   if(run!==revision)return;
   $('frame').value=i;draw();$('renderInfo').textContent='Расчёт кадров · '+(i+1)+' / '+count;
   let frame=await createImageBitmap(canvas,{resizeWidth:640,resizeHeight:480});
   if(run!==revision){frame.close();return}
   cache[i]=frame;
   if(i%4===0)await new Promise(r=>requestAnimationFrame(r))
  }
  $('renderInfo').textContent='В памяти · '+count+' кадров · 640 × 480'
 }finally{if(run===revision){$('frame').value=prev;draw()}}
});
