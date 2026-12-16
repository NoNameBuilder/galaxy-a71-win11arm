@echo off
echo A71 INSTALL START
echo A71: running wpeinit
wpeinit
echo A71: wpeinit rc=%errorlevel%
echo A71: assign S: and W:
diskpart /s X:\a71\diskpart.txt
echo A71: diskpart rc=%errorlevel%
if exist W:\Windows\System32\winload.efi goto havewindows
echo A71: W: does not hold Windows
goto end
:havewindows
call X:\a71\install.cmd
:end
echo A71 INSTALL SCRIPT RETURNED
ping -n 1000 127.0.0.1 >nul
