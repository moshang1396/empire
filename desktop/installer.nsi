; 帝国扩张 · Windows 免安装单文件打包脚本
; 前置：npm install && npm run build 后，将 dist/desktop/win-unpacked 内容复制到本目录 app/ 下，
;       并将主 exe 重命名为 EmpireExpansion.exe，然后在本目录执行 makensis installer.nsi
Unicode true
Name "Empire Expansion"
OutFile "EmpireExpansion.exe"
InstallDir "$LOCALAPPDATA\EmpireExpansion\app"
RequestExecutionLevel user
SilentInstall silent
AutoCloseWindow true
SetCompressor /SOLID lzma
SetCompressorDictSize 64
Icon "icon.ico"
VIProductVersion "1.0.0.0"
VIFileVersion "1.0.0.0"
VIAddVersionKey "ProductName" "Empire Expansion"
VIAddVersionKey "FileDescription" "Empire Expansion"
VIAddVersionKey "CompanyName" "Empire Expansion"
VIAddVersionKey "LegalCopyright" "Copyright (C) 2026"

Section
  ReadRegStr $0 HKCU "Software\EmpireExpansion" "Version"
  StrCmp $0 "1.0.0" already_extracted
  SetOutPath "$INSTDIR"
  File /r "app\*.*"
  WriteRegStr HKCU "Software\EmpireExpansion" "Version" "1.0.0"
already_extracted:
  ExecWait '"$INSTDIR\EmpireExpansion.exe"'
SectionEnd
