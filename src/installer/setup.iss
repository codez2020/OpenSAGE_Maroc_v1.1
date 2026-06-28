[Setup]
AppName=OpenSAGE Maroc
AppVersion=1.1
AppPublisher=OpenSAGE
AppPublisherURL=https://opencode.ai
DefaultDirName={autopf}\OpenSAGE Maroc
DefaultGroupName=OpenSAGE Maroc
UninstallDisplayIcon={app}\OpenSAGE_Maroc.exe
Compression=lzma2
SolidCompression=yes
OutputDir=..\dist\installer
OutputBaseFilename=OpenSAGE_Maroc_1.1_Setup
SetupIconFile=..\assets\icon.ico
PrivilegesRequired=admin
ArchitecturesInstallIn64BitMode=x64compatible
DisableProgramGroupPage=no
CloseApplications=yes

[Languages]
Name: "french"; MessagesFile: "compiler:Languages\French.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Creer un raccourci sur le bureau"; GroupDescription: "Raccourcis:"

[Files]
; App compiled (PyInstaller)
Source: "..\dist\OpenSAGE_Maroc\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
; Guides et manuels
Source: "..\..\_config\*"; DestDir: "{app}\_config"; Flags: ignoreversion recursesubdirs createallsubdirs
; Modeles et PDF fillables
Source: "..\..\MODELLES\*"; DestDir: "{app}\MODELLES"; Flags: ignoreversion recursesubdirs createallsubdirs
; Scripts Python et outils
Source: "..\..\TOOLS\*"; DestDir: "{app}\TOOLS"; Flags: ignoreversion recursesubdirs createallsubdirs

[Dirs]
Name: "{app}"; Permissions: users-modify
Name: "{localappdata}\OpenSAGE_Maroc\data"; Permissions: users-full

[Icons]
Name: "{group}\OpenSAGE Maroc"; Filename: "{app}\OpenSAGE_Maroc.exe"; IconFilename: "{app}\OpenSAGE_Maroc.exe"; WorkingDir: "{app}"; Comment: "Comptabilite conforme CGNC Maroc"
Name: "{group}\Ressources (modeles, manuels, outils)"; Filename: "{app}"; WorkingDir: "{app}"
Name: "{commondesktop}\OpenSAGE Maroc"; Filename: "{app}\OpenSAGE_Maroc.exe"; IconFilename: "{app}\OpenSAGE_Maroc.exe"; WorkingDir: "{app}"; Tasks: desktopicon
Name: "{group}\Desinstaller OpenSAGE Maroc"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\OpenSAGE_Maroc.exe"; Description: "Lancer OpenSAGE Maroc"; Flags: postinstall nowait skipifsilent shellexec

[Code]
procedure CurStepChanged(CurStep: TSetupStep);
var
  DataDir: String;
begin
  if CurStep = ssPostInstall then
  begin
    DataDir := ExpandConstant('{localappdata}\OpenSAGE_Maroc\data');
    if not DirExists(DataDir) then
      CreateDir(DataDir);
  end;
end;
