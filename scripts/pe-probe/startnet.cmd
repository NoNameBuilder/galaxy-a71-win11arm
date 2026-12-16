@echo off
echo A71 PROBE START
echo A71: running wpeinit
wpeinit
echo A71: wpeinit rc=%errorlevel%
echo A71: diskpart list disk / volume
diskpart /s X:\a71\list.txt
echo A71: disk geometry probe
X:\a71\probe.exe > X:\a71\probe.out
type X:\a71\probe.out
for %%d in (A B C D E F G H I J K L M N O P Q R S T U V W Y Z) do if exist %%d:\ copy /y X:\a71\probe.out %%d:\a71-probe.txt >nul 2>&1
echo A71 PROBE DONE
ping -n 1000 127.0.0.1 >nul
