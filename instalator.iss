[Setup]
; Podstawowe informacje o programie
AppName=WinSRTtranslator
AppVersion=1.0.2
AppPublisher=Ireneusz Kutrzuba
DefaultDirName={autopf}\WinSRTtranslator
DefaultGroupName=WinSRTtranslator
UninstallDisplayIcon={app}\WinSRTtranslator.exe
SetupIconFile=icon.ico
Compression=lzma
SolidCompression=yes

; Nazwa pliku instalacyjnego, który powstanie w Moich Dokumentach
OutputBaseFilename=WinSRTtranslator_v1.0.2_Setup
OutputDir=userdocs:Inno Setup Outputs

; Wymuszanie uprawnień administratora przy instalacji i działaniu
PrivilegesRequired=admin

[Languages]
Name: "polish"; MessagesFile: "compiler:Languages\Polish.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Główny plik programu z folderu dist (zmieniamy nazwę na docelową podczas kopiowania)
Source: "dist\Kirek_Translator_Win.exe"; DestDir: "{app}"; DestName: "WinSRTtranslator.exe"; Flags: ignoreversion
; Ikona programu dla systemu
Source: "icon.ico"; DestDir: "{app}"; Flags: ignoreversion
; DOŁĄCZANIE INSTRUKCJI TXT
Source: "instrukcja.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; Skrót w Menu Start
Name: "{group}\WinSRTtranslator"; Filename: "{app}\WinSRTtranslator.exe"
; Skrót na Pulpicie
Name: "{autodesktop}\WinSRTtranslator"; Filename: "{app}\WinSRTtranslator.exe"; Tasks: desktopicon

[Messages]
; Informacja powitalna w instalatorze
polish.WelcomeLabel2=WinSRTtranslator by Ireneusz Kutrzuba.%n%nProgram wymaga uprawnień administratora do poprawnego zapisywania ustawień i postępów tłumaczenia w folderze instalacyjnym.

[Run]
; Uruchomienie programu po zakończeniu instalacji
Filename: "{app}\WinSRTtranslator.exe"; Description: "{cm:LaunchProgram,WinSRTtranslator}"; Flags: nowait postinstall skipifsilent