"""Install wheel dependencies beside the launcher without changing Blender."""
from pathlib import Path
import sys, subprocess, importlib.util
root=Path(__file__).resolve().parent
target=root/('packages%d%d'%sys.version_info[:2])
if importlib.util.find_spec("pip") is None:
    try:
        import ensurepip
        sys.path.insert(0,str(next((Path(ensurepip.__file__).parent/'_bundled').glob('pip-*.whl'))))
    except (ImportError, StopIteration):
        sys.exit('Python with pip required. Set GLADIUS_PYTHON to a Python 3.11+ installation and retry.')
from pip._internal.cli.main import main
result=main(['install','--only-binary=:all:','--upgrade','--target',str(target),'Pillow>=11.3,<14','numpy>=1.26,<3'])
if result:sys.exit(result)
sys.path.insert(0,str(target))
import PIL.Image,numpy
print('Textures ready. Start the app with Start.cmd.')
