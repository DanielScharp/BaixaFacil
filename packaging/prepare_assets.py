"""Separa FFmpeg e Node.js do sistema em que o build está rodando.

Os dois vão dentro do instalador, para o usuário não precisar instalar nada.
Uso: python packaging/prepare_assets.py
"""
from pathlib import Path
import io
import json
import platform
import shutil
import sys
import tarfile
import urllib.request
import zipfile

ASSETS = Path(__file__).resolve().parent / 'assets'
WINDOWS = sys.platform == 'win32'


def fetch(address):
    request = urllib.request.Request(address, headers={'User-Agent': 'BaixaFacil-build'})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def prepare_ffmpeg():
    import imageio_ffmpeg
    source = Path(imageio_ffmpeg.get_ffmpeg_exe())
    target = ASSETS / 'bin' / ('ffmpeg.exe' if WINDOWS else 'ffmpeg')
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    target.chmod(0o755)
    print('FFmpeg:', source, '->', target)


def prepare_node():
    releases = json.loads(fetch('https://nodejs.org/dist/index.json'))
    version = next(item['version'] for item in releases if item.get('lts'))
    machine = platform.machine().lower()
    arch = 'arm64' if machine in ('arm64', 'aarch64') else 'x64'
    target = ASSETS / 'node' / ('node.exe' if WINDOWS else 'node')
    target.parent.mkdir(parents=True, exist_ok=True)
    if WINDOWS:
        name = f'node-{version}-win-{arch}'
        archive = zipfile.ZipFile(io.BytesIO(fetch(f'https://nodejs.org/dist/{version}/{name}.zip')))
        target.write_bytes(archive.read(f'{name}/node.exe'))
    else:
        system = 'darwin' if sys.platform == 'darwin' else 'linux'
        name = f'node-{version}-{system}-{arch}'
        data = fetch(f'https://nodejs.org/dist/{version}/{name}.tar.gz')
        with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
            member = archive.extractfile(f'{name}/bin/node')
            target.write_bytes(member.read())
        target.chmod(0o755)
    print('Node.js:', version, arch, '->', target)


if __name__ == '__main__':
    shutil.rmtree(ASSETS, ignore_errors=True)
    prepare_ffmpeg()
    prepare_node()
