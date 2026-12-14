; Instalador do Windows (Inno Setup 6). Não exige administrador.
; Uso: iscc /DMyVersion=1.4.0 packaging\windows-installer.iss

#ifndef MyVersion
  #define MyVersion "0.0.0"
#endif

[Setup]
AppId={{8E5B3F7A-5C2D-4B7E-9A51-3C0D2B6F1A11}
AppName=Baixa Fácil
AppVersion={#MyVersion}
AppPublisher=Daniel Scharp
DefaultDirName={localappdata}\Programs\BaixaFacil
DefaultGroupName=Baixa Fácil
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\installers
OutputBaseFilename=BaixaFacil-{#MyVersion}-Windows-Instalador
SetupIconFile=..\icon.ico
UninstallDisplayIcon={app}\BaixaFacil.exe
UninstallDisplayName=Baixa Fácil
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=yes

[Languages]
Name: "pt"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\dist\BaixaFacil\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[InstallDelete]
; Remove arquivos de uma versão anterior antes de copiar a nova.
Type: filesandordirs; Name: "{app}\_internal"

[Icons]
Name: "{group}\Baixa Fácil"; Filename: "{app}\BaixaFacil.exe"
Name: "{autodesktop}\Baixa Fácil"; Filename: "{app}\BaixaFacil.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\BaixaFacil.exe"; Description: "{cm:LaunchProgram,Baixa Fácil}"; Flags: nowait postinstall skipifsilent
