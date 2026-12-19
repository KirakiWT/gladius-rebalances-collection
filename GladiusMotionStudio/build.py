"""Build the portable application. Only Python's standard library is needed."""
import zipfile, zipapp, pathlib, tempfile, shutil,sys,ast
base=pathlib.Path(__file__).resolve().parent
def build():
    if sys.version_info<(3,10):raise SystemExit('Python 3.10+ required')
    with tempfile.TemporaryDirectory() as t:
        temp=pathlib.Path(t)
        for file in ('__main__.py','ui.html','engine.py','desktop.py','textures.py','maps_io.py','normal_map.py','viewer.js'):
            src=base/'src'/file
            if file.endswith('.py'):ast.parse(src.read_text(encoding='utf8'))
            shutil.copyfile(src,temp/file)
        zipapp.create_archive(temp,base/'MotionStudio.pyz',compressed=True)
    print('OK:',base/'MotionStudio.pyz')
    if '--package' in sys.argv:
        with zipfile.ZipFile(base/'GladiusMotionStudio.zip','w',zipfile.ZIP_DEFLATED) as z:
            for fn in ['MotionStudio.pyz','build.py','Start.cmd','Build.cmd','Run.cmd','Pathfinder.json','Winged.json','HateAngel.json','README.md','AGENTS.md','src/__main__.py','src/engine.py','src/ui.html','tests/test_export.py','tests/test_flight.py','src/desktop.py','src/maps_io.py','src/normal_map.py','tests/test_normal.py','src/textures.py','src/viewer.js','SetupTextures.cmd','SelectBlender.cmd','install_maps.py','tests/test_ui.py','tests/test_maps.py']:
                z.write(base/fn,'GladiusMotionStudio/'+fn)
        print('OK:',base/'GladiusMotionStudio.zip')
if __name__=='__main__':build()
