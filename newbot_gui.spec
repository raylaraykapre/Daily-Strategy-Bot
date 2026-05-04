# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for newbot GUI

block_cipher = None

a = Analysis(
    ['newbot_gui.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('mobile_config.json', '.'),
        ('bot_state.json', '.'),
    ],
    hiddenimports=['tkinter', 'logging', 'json', 'threading', 'queue'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludedimports=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='newbot',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

# Windows bundle
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='newbot',
)
