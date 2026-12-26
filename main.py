"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture to /output/entry.png. The picture was generated
offline from the scene brief in scene_brief.txt; this program ships it
unchanged and writes it where the bounty's gate reads it.

Usage: python3 -P -s main.py [output-dir]
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCENE = os.path.join(HERE, 'scene.png')
MAX_BYTES = 1048576
SIZE = (1024, 1024)
PNG_MAGIC = b'\x89PNG\r\n\x1a\n'


def output_dir(argv):
    """The directory the picture goes in: argument, grader variable, /output."""
    for candidate in (argv[1] if len(argv) > 1 else None,
                      os.environ.get('MAKEFUN_OUTPUT_DIR'), '/output'):
        if candidate:
            return candidate
    return '/output'


def gate_check(path):
    """The bounty's gate, applied here with the standard library alone so a
    bad entry never reaches the server: a whole PNG, 1024x1024, at most 1 MiB."""
    with open(path, 'rb') as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise SystemExit('entry is not a PNG')
    if head[12:16] != b'IHDR':
        raise SystemExit('entry has no IHDR chunk')
    width, height = struct.unpack('>II', head[16:24])
    if (width, height) != SIZE:
        raise SystemExit('entry is {0}x{1}, not 1024x1024'.format(width, height))
    n = os.path.getsize(path)
    if n > MAX_BYTES:
        raise SystemExit('entry is {0} bytes, over the {1} byte cap'.format(n, MAX_BYTES))
    return n


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    d = output_dir(argv)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, 'entry.png')
    shutil.copyfile(SCENE, path)
    n = gate_check(path)
    print('{0}: {1} bytes, PNG {2}x{3}'.format(path, n, *SIZE))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
