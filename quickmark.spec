# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Quickmark SSG.
Build: pyinstaller quickmark.spec
"""
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files

PROJECT_ROOT = Path(SPECPATH)
ASSETS_DIR = PROJECT_ROOT / 'assets'
MACOS = sys.platform == 'darwin'

a = Analysis(
    ['gui.py'],
    pathex=[str(PROJECT_ROOT / 'src')],
    binaries=[],
    datas=[
        ('template.html', '.'),
        ('content', 'content'),
        ('static', 'static'),
        (str(ASSETS_DIR / 'icon.png'), 'assets'),
        (str(ASSETS_DIR / 'favicon.png'), 'assets'),
    ] + collect_data_files('flet') + collect_data_files('flet_web', subdir='web'),
    optimize=1,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    *([] if MACOS else [a.binaries, a.datas]),
    exclude_binaries=MACOS,
    name='quickmark',
    console=False,
    icon=str(ASSETS_DIR / 'quickmark.ico') if sys.platform == 'win32' else None,
)

if MACOS:
    coll = COLLECT(exe, a.binaries, a.datas, name='quickmark')
    app = BUNDLE(coll, name='Quickmark.app', icon=str(ASSETS_DIR / 'quickmark.icns'))
