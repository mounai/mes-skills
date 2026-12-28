; Installateur Windows du logiciel de soutien (NSIS).
; Construire : makensis -DSOURCE="<dossier dist win32>" -DSORTIE="<fichier .exe>" bureau/installateur.nsi
Unicode true
SetCompressor /SOLID lzma
!include "MUI2.nsh"

Name "Soutien scolaire"
OutFile "${SORTIE}"
InstallDir "$LOCALAPPDATA\Programs\Soutien scolaire"
RequestExecutionLevel user
BrandingText "Soutien scolaire"

!define MUI_ICON "${ICONE}"
!define MUI_UNICON "${ICONE}"
!define MUI_FINISHPAGE_RUN "$INSTDIR\Soutien scolaire.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Lancer Soutien scolaire"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "French"

Section "Installer"
  SetOutPath "$INSTDIR"
  File /r "${SOURCE}/*"
  File /oname=icone.ico "${ICONE}"
  CreateDirectory "$SMPROGRAMS\Soutien scolaire"
  CreateShortcut "$SMPROGRAMS\Soutien scolaire\Soutien scolaire.lnk" "$INSTDIR\Soutien scolaire.exe" "" "$INSTDIR\icone.ico"
  CreateShortcut "$SMPROGRAMS\Soutien scolaire\Désinstaller.lnk" "$INSTDIR\Desinstaller.exe"
  CreateShortcut "$DESKTOP\Soutien scolaire.lnk" "$INSTDIR\Soutien scolaire.exe" "" "$INSTDIR\icone.ico"
  WriteUninstaller "$INSTDIR\Desinstaller.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SoutienScolaire" "DisplayName" "Soutien scolaire"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SoutienScolaire" "UninstallString" "$\"$INSTDIR\Desinstaller.exe$\""
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SoutienScolaire" "DisplayIcon" "$INSTDIR\Soutien scolaire.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SoutienScolaire" "Publisher" "Soutien scolaire"
SectionEnd

Section "Uninstall"
  Delete "$DESKTOP\Soutien scolaire.lnk"
  RMDir /r "$SMPROGRAMS\Soutien scolaire"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SoutienScolaire"
SectionEnd
