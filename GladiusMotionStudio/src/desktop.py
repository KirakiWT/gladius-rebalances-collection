import os,sys,shutil,subprocess,re
from pathlib import Path

settings=Path(os.getenv('LOCALAPPDATA') or Path.home())/'GladiusMotionStudio'/'blender.txt'
def resolve(value):
    path=os.path.expandvars(value.strip().strip('"'))
    if not path:return ''
    p=Path(path).expanduser()
    if p.is_dir():
        candidates=[p/'blender.exe',p/'blender',p/'Contents/MacOS/Blender']
        candidates.extend(sorted(p.glob('Blender */blender.exe'), key=lambda x:[int(v) for v in re.findall(r'\d+',x.parent.name)],reverse=True))
        return str(next((i for i in candidates if i.is_file()),p))
    return shutil.which(path) or str(p)

def winpick(kind):
    import ctypes as c
    from ctypes import wintypes as w
    ptr=c.c_void_p
    user=c.WinDLL('user32')
    user.GetForegroundWindow.restype=ptr
    owner=user.GetForegroundWindow()
    buf=c.create_unicode_buffer(32768)
    if kind=='dir':
        class BROWSEINFO(c.Structure):
            _fields_=[('owner',ptr),('root',ptr),('display',w.LPWSTR),('title',w.LPCWSTR),('flags',w.UINT),
                      ('callback',ptr),('param',w.LPARAM),('image',c.c_int)]
        shell=c.WinDLL('shell32')
        ole=c.WinDLL('ole32')
        ole.CoInitializeEx.argtypes=[ptr,w.DWORD]
        hr=ole.CoInitializeEx(None,2)
        if hr<0:raise OSError('COM initialization failed')
        try:
            bi=BROWSEINFO(owner,None,c.cast(c.create_unicode_buffer(32768),w.LPWSTR),'Выберите папку',0x51)
            shell.SHBrowseForFolderW.restype=ptr
            item=shell.SHBrowseForFolderW(c.byref(bi))
            if not item:return ''
            try:
                if not shell.SHGetPathFromIDListW(ptr(item),buf):raise OSError('Выберите локальную папку')
                return buf.value
            finally:ole.CoTaskMemFree(ptr(item))
        finally:ole.CoUninitialize()
    class OPENFILENAME(c.Structure):
        _fields_=[('size',w.DWORD),('owner',ptr),('instance',ptr),('filter',w.LPCWSTR),('custom',ptr),
                  ('maxcustom',w.DWORD),('index',w.DWORD),('file',w.LPWSTR),('maxfile',w.DWORD),
                  ('filetitle',ptr),('maxtitle',w.DWORD),('dir',ptr),('title',w.LPCWSTR),('flags',w.DWORD),
                  ('offset',w.WORD),('extension',w.WORD),('default',ptr),('data',w.LPARAM),('hook',ptr),
                  ('template',ptr),('reserved',ptr),('dwReserved',w.DWORD),('flagsEx',w.DWORD)]
    mask={'file':'*.blend','exe':'blender.exe','map':'*.dds;*.png;*.tga;*.jpg;*.jpeg;*.bmp;*.tif;*.tiff'}[kind]
    spec=OPENFILENAME()
    spec.size=c.sizeof(spec);spec.owner=owner;spec.index=1
    spec.filter='Файлы ('+mask+')\0'+mask+'\0Все файлы\0*.*\0\0'
    spec.file=c.cast(buf,w.LPWSTR);spec.maxfile=len(buf)
    spec.flags=0x80000|0x1000|0x800|8|4
    dialog=c.WinDLL('comdlg32')
    if dialog.GetOpenFileNameW(c.byref(spec)):return buf.value
    error=dialog.CommDlgExtendedError()
    if error:raise OSError(f'Windows 0x{error:X}')
    return ''

def pick(kind):
    if os.name=='nt':return winpick(kind)
    if sys.platform=='darwin':
        cmd=['osascript','-e','POSIX path of (choose '+('folder' if kind=='dir' else 'file')+')']
    else:
        cmd=['zenity','--file-selection']+(['--directory'] if kind=='dir' else [])
    p=subprocess.run(cmd,capture_output=True,encoding='utf8')
    if p.returncode and not (p.returncode==1 and (not p.stderr or '-128' in p.stderr)):
        raise OSError(p.stderr)
    return p.stdout.strip()

def listing(value,kind):
    if value=='@drives' and os.name=='nt':
        import ctypes
        flags=ctypes.windll.kernel32.GetLogicalDrives()
        return dict(path='',parent='',dirs=[chr(65+i)+':\\' for i in range(26) if flags&(1<<i)],files=[])
    here=Path(value or Path.home()).expanduser().resolve()
    if here.is_file():here=here.parent
    if not here.is_dir():here=Path.home()
    entries=sorted(here.iterdir(),key=lambda i:i.name.lower())
    suffix={'map':('.dds','.png','.tga','.jpg','.jpeg','.bmp','.tif','.tiff'),'file':('.blend',),'exe':('.exe',''),'dir':()}[kind]
    return dict(path=str(here),parent=str(here.parent),dirs=[str(i) for i in entries if i.is_dir()],
                files=[str(i) for i in entries if i.suffix.lower() in suffix and i.is_file()])

def companions(path):
    """Match one atlas family only. Never combine unrelated units."""
    source=Path(path.strip().strip('"')).expanduser()
    if not source.is_file():raise ValueError('Выберите .blend либо одну из карт')
    families={}
    for entry in source.parent.iterdir():
        if entry.suffix.lower() not in ('.png','.dds','.tga','.jpg','.jpeg','.bmp','.tif','.tiff') or not entry.is_file():continue
        match=re.fullmatch(r'(.*?)[_. -]?(diffuse|basecolor|base_color|albedo|base|normal|normals|nrm|sic)',entry.stem,re.I)
        if not match:continue
        base,kind=match.groups()
        key={'sic':'SIC','normal':'Normal','normals':'Normal','nrm':'Normal'}.get(kind.lower(),'Diffuse')
        family=families.setdefault(base.lower(),{})
        if key not in family or entry==source or (entry.suffix.lower()=='.png' and family[key]!=source):
            family[key]=entry
    for base,maps in families.items():
        if source in maps.values():return {k:str(v) for k,v in maps.items()}
    ranked=sorted(families.items(),key=lambda x:(x[0]==source.stem.lower(),len(x[1])),reverse=True)
    if not ranked:raise ValueError('Рядом нет карт с суффиксами Diffuse, Normal или SIC. Выберите карты вручную.')
    if len(ranked)>1 and ranked[0][0]!=source.stem.lower() and len(ranked[0][1])==len(ranked[1][1]):
        raise ValueError('Несколько комплектов. Сначала выберите одну карту нужного комплекта.')
    return {k:str(v) for k,v in ranked[0][1].items()}
