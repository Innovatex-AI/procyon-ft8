"""What makes this copy Procyon-inno and not Procyon: its name, port, folders
and where it looks for updates. Everything that must differ, so both can be
installed and open on one computer, is here (the Mac app's own settings are in
packaging/macos/).

Procyon-inno is a modified version of Procyon by Justin Stapleton, KR1TTR
(https://github.com/KR1TTR/procyon-ft8), under the same licence, GPLv3."""

APP_NAME = "Procyon-inno"
REPO = "Innovatex-AI/procyon-ft8"
PORT = 8173                          # Procyon uses 8073
DATA_FOLDER = "Procyon-inno"         # Mac and Windows; Linux: in lower case
COOKIE = "procyon_inno_session"      # browsers share cookies between ports of one computer
RELEASES_URL = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES_PAGE = f"https://github.com/{REPO}/releases"
