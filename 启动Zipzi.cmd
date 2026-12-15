@echo off
if not exist "%~dp0runtime\zipzi_tools\editor\lib\app\zipzi-editor.exe" (
  echo YuaMotion - Download and extract YuaMotion-Windows-x64.zip from Releases first.
  pause
  exit /b 1
)
start "" "%~dp0runtime\zipzi_tools\editor\lib\app\zipzi-editor.exe"
