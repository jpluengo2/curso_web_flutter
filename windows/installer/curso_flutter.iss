; Script de instalador Inno Setup 6 para Curso de Programación en Flutter v1.1.0
; Compilar con:
;   ISCC.exe windows\installer\curso_flutter.iss

#define MyAppName "Curso de Programación en Flutter"
#define MyAppVersion "1.1.0"
#define MyAppPublisher "Curso de Programación en Flutter"
#define MyAppExeName "CursoProgramacionFlutter.exe"
#define MyReleaseDir "..\..\build\windows\x64\runner\Release"

[Setup]
AppId={{8C4E7F2A-4D91-4B6E-9A55-2F6C8D1B9E01}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\CursoProgramacionFlutter
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
OutputDir=..\..\dist\windows
OutputBaseFilename=CursoProgramacionFlutter_Setup_v{#MyAppVersion}
SetupIconFile=..\runner\resources\app_icon.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "{#MyReleaseDir}\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#MyReleaseDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\..\docs\Libro_Curso_Flutter.pdf"; DestDir: "{app}\docs"; Flags: ignoreversion
Source: "..\..\docs\ARQUITECTURA_Y_PROYECTO.md"; DestDir: "{app}\docs"; Flags: ignoreversion
Source: "..\..\docs\GUIA_INCORPORACION_CAPITULOS.md"; DestDir: "{app}\docs"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\Manual de Estudio (PDF)"; Filename: "{app}\docs\Libro_Curso_Flutter.pdf"
Name: "{group}\Desinstalar {#MyAppName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent
