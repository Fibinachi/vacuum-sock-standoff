"""Checks the entry the way the bounty's gate does."""
import os
import subprocess
import sys
import tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = tempfile.mkdtemp()
    subprocess.run([sys.executable, '-P', '-s', os.path.join(HERE, 'main.py'), out], check=True)
    path = os.path.join(out, 'entry.png')
    im = Image.open(path)
    assert im.format == 'PNG', im.format
    assert im.size == (1024, 1024), im.size
    assert os.path.getsize(path) <= 1048576, os.path.getsize(path)
    scene = os.path.join(HERE, 'scene.png')
    assert open(path, 'rb').read() == open(scene, 'rb').read()
    print('entry ok:', im.format, im.size, os.path.getsize(path), 'bytes')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
