# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_submodules

hiddenimports = ['rich._unicode_data.unicode17-0-0']
hiddenimports += collect_submodules('rich._unicode_data')
hiddenimports += collect_submodules('chardet')


a = Analysis(
    ['zerorot\\__main__.py'],
    pathex=['.'],
    binaries=[],
    datas=[('zerorot/data', 'zerorot/data'), ('zerorot/templates', 'zerorot/templates')],
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='zerorot',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
