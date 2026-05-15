@echo off
cd /d "%~dp0"
echo Starting Agent Dashboard...
node server.js >> server.log 2>&1
