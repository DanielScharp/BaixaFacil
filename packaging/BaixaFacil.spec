# -*- mode: python ; coding: utf-8 -*-
# Gera o aplicativo completo (Python, motor, FFmpeg e Node.js inclusos).
# Uso: pyinstaller packaging/BaixaFacil.spec --noconfirm
import re
import sys
from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

ROOT = Path(SPECPATH).parent
ASSETS = Path(SPECPATH) / 'assets'
VERSION = re.search(r"VERSION = '([^']+)'", (ROOT / 'app.py').read_text(encoding='utf-8')).group(1)

binaries = [(str(path), 'bin') for path in (ASSETS / 'bin').iterdir()]
binaries += [(str(path), 'node') for path in (ASSETS / 'node').iterdir()]
datas = [(str(ROOT / 'icon.ico'), '.'), (str(ROOT / 'LEIA-ME.txt'), '.')]
datas += collect_data_files('yt_dlp_ejs')
hiddenimports = collect_submodules('yt_dlp_ejs') + ['certifi']

a = Analysis(
    [str(ROOT / 'app.py')],
    pathex=[str(ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    # O FFmpeg já vai em bin/; evita levar uma segunda cópia.
    excludes=['imageio_ffmpeg'],
    noarchive=False,
)
pyz = PYZ(a.pure)

gui = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name='BaixaFacil',
    console=False,
    icon=str(ROOT / 'icon.ico'),
    upx=False,
)
executables = [gui]
if sys.platform == 'win32':
    # Cópia de console usada pelas tarefas em segundo plano. Ela permite ler a
    # saída do download sem abrir janela preta (o app usa CREATE_NO_WINDOW).
    executables.append(EXE(
        pyz, a.scripts, [],
        exclude_binaries=True,
        name='BaixaFacil-tarefas',
        console=True,
        icon=str(ROOT / 'icon.ico'),
        upx=False,
    ))

coll = COLLECT(*executables, a.binaries, a.datas, name='BaixaFacil', upx=False)

if sys.platform == 'darwin':
    app = BUNDLE(
        coll,
        name='BaixaFacil.app',
        icon=str(ROOT / 'icon.ico'),
        bundle_identifier='br.com.danielscharp.baixafacil',
        version=VERSION,
        info_plist={
            'CFBundleDisplayName': 'Baixa Fácil',
            'CFBundleName': 'Baixa Fácil',
            'CFBundleShortVersionString': VERSION,
            'NSHighResolutionCapable': True,
            'LSMinimumSystemVersion': '11.0',
        },
    )
