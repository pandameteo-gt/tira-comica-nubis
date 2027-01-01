@echo off
cd /d "%~dp0"
echo Paso 1 de 2: voces de Azure
call "%~dp01_VOCES_AZURE.bat"
echo Paso 2 de 2: voces de la IA local
call "%~dp02_VOCES_IA_LOCAL.bat"
