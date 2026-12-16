@echo off
echo A71 WIN ENTRY
echo A71: running wpeinit
wpeinit
echo A71: mount ESP on S:
mountvol S: /S
echo A71: mountvol rc=%errorlevel%
set WIN=
for %%d in (C D E F G H I J K L M N O P Q R S T U V W Y Z) do if exist %%d:\Windows\System32\winload.efi set WIN=%%d
echo A71: WIN=%WIN%
if not defined WIN goto nowin
echo A71: bcdboot %WIN%\Windows
bcdboot %WIN%\Windows /s S: /f UEFI
echo A71: bcdboot rc=%errorlevel%
bcdedit /store S:\EFI\Microsoft\Boot\BCD /set {default} testsigning on
bcdedit /store S:\EFI\Microsoft\Boot\BCD /set {default} nointegritychecks on
echo A71: WINDOWS ENTRY WRITTEN
goto reboot
:nowin
echo A71: NO WINDOWS VOLUME
diskpart /s X:\a71\list.txt
:reboot
ping -n 8 127.0.0.1 >nul
wpeutil reboot
