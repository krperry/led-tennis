; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{3103B93E-7D59-5899-B67F-4AA83AF99409}
AppName=LED Tennis
AppVersion={#AppVersion}
AppVerName=LED Tennis {#AppVersion}
DefaultDirName={autopf}\LED Tennis
DefaultGroupName=LED Tennis
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDTennisSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDTennis.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDTennis\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Tennis"; Filename: "{app}\LEDTennis.exe"
Name: "{autodesktop}\LED Tennis"; Filename: "{app}\LEDTennis.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDTennis.exe"; Description: "&Play LED Tennis now"; Flags: nowait postinstall skipifsilent
