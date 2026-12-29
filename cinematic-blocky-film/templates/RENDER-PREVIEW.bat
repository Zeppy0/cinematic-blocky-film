@echo off
REM Cinematic Blocky Film - one-button preview render (Windows, RTX GPU)
REM Edit BLENDER path if needed. No PowerShell typing.
set BLENDER=C:\Program Files\Blender Foundation\Blender 5.2\blender.exe
cd /d %~dp0
"%BLENDER%" --background --python scripts\animate_beat.py -- --out preview_frames --frames 90
python scripts\render_preview.py --frames preview_frames --out preview.mp4 --fps 30
start preview.mp4
pause
