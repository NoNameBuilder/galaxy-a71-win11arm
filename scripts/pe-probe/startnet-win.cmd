@echo off
echo A71 WINDOWS ENTRY
echo A71: running wpeinit
wpeinit
echo A71: assign S: and W:
diskpart /s X:\a71\diskpart.txt
echo A71: diskpart rc=%errorlevel%
if exist W:\Windows\System32\winload.efi goto havewindows
echo A71: NO WINDOWS ON W:
goto reboot
:havewindows
echo A71: bcdboot
bcdboot W:\Windows /s S: /f UEFI
echo A71: bcdboot rc=%errorlevel%
bcdedit /store S:\EFI\Microsoft\Boot\BCD /set {default} testsigning on
bcdedit /store S:\EFI\Microsoft\Boot\BCD /set {default} nointegritychecks on
echo A71: WINDOWS ENTRY WRITTEN
:reboot
ping -n 8 127.0.0.1 >nul
wpeutil reboot
