; NSIS Installer Script for newbot (Daily Levels Trading Bot)
; Generates professional Windows installer

!include "MUI2.nsh"
!include "FileFunc.nsh"
!include "nsDialogs.nsh"

; Installer properties
Name "newbot - Daily Levels Trading Bot"
OutFile "newbot-installer.exe"
InstallDir "$PROGRAMFILES\newbot"
InstallDirRegKey HKCU "Software\newbot" "InstallPath"

; Version info
VIProductVersion "1.0.0.0"
VIAddVersionKey "ProductName" "newbot"
VIAddVersionKey "ProductVersion" "1.0"
VIAddVersionKey "FileVersion" "1.0"
VIAddVersionKey "FileDescription" "Daily Levels Trading Bot for Bybit"
VIAddVersionKey "LegalCopyright" "Copyright © 2026"

; MUI Settings
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_LICENSE "LICENSE.txt"
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_LANGUAGE "English"

; Sections
Section "Install"
    SetOutPath "$INSTDIR"
    
    ; Copy main files
    File "dist\newbot\newbot.exe"
    File "mobile_config.json"
    File "bot_state.json"
    File "requirements.txt"
    File "README.md"
    File "QUICK_START.md"
    File "INSTALL_GUIDE.md"
    File "LICENSE.txt"
    
    ; Copy python files for reference
    File "bot_mobile_lite.py"
    File "bybit_client_lite.py"
    File "daily_levels_strategy.py"
    File "newbot_gui.py"
    
    ; Create desktop shortcut
    CreateShortCut "$DESKTOP\newbot.lnk" "$INSTDIR\newbot.exe"
    
    ; Create start menu shortcuts
    CreateDirectory "$SMPROGRAMS\newbot"
    CreateShortCut "$SMPROGRAMS\newbot\newbot.lnk" "$INSTDIR\newbot.exe"
    CreateShortCut "$SMPROGRAMS\newbot\Configuration.lnk" "$INSTDIR\mobile_config.json"
    CreateShortCut "$SMPROGRAMS\newbot\Uninstall.lnk" "$INSTDIR\uninstall.exe"
    
    ; Create uninstaller
    WriteUninstaller "$INSTDIR\uninstall.exe"
    
    ; Write install info to registry
    WriteRegStr HKCU "Software\newbot" "InstallPath" "$INSTDIR"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\newbot" "DisplayName" "newbot - Daily Levels Trading Bot"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\newbot" "UninstallString" "$INSTDIR\uninstall.exe"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\newbot" "InstallLocation" "$INSTDIR"
    
    ; Display completion message
    MessageBox MB_OK "newbot has been successfully installed!$\r$\n$\r$\n1. Edit mobile_config.json with your API keys$\r$\n2. Configure trading preferences in the GUI$\r$\n3. Run newbot.exe to start trading"
    
SectionEnd

Section "Uninstall"
    ; Remove installed files
    Delete "$INSTDIR\newbot.exe"
    Delete "$INSTDIR\mobile_config.json"
    Delete "$INSTDIR\bot_state.json"
    Delete "$INSTDIR\requirements.txt"
    Delete "$INSTDIR\README.md"
    Delete "$INSTDIR\QUICK_START.md"
    Delete "$INSTDIR\INSTALL_GUIDE.md"
    Delete "$INSTDIR\LICENSE.txt"
    Delete "$INSTDIR\bot_mobile_lite.py"
    Delete "$INSTDIR\bybit_client_lite.py"
    Delete "$INSTDIR\daily_levels_strategy.py"
    Delete "$INSTDIR\newbot_gui.py"
    Delete "$INSTDIR\uninstall.exe"
    
    ; Remove directories
    RMDir /r "$INSTDIR"
    RMDir /r "$SMPROGRAMS\newbot"
    Delete "$DESKTOP\newbot.lnk"
    
    ; Remove registry entries
    DeleteRegKey HKCU "Software\newbot"
    DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\newbot"
    
SectionEnd
