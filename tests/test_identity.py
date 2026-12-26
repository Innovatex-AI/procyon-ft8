"""Identity: Procyon-inno keeps apart from Procyon on the same computer."""

import os
import re

from procyon import identity, newversion, system
from procyon.auth import COOKIE
from procyon.geo import Logbook
from procyon.udp import WsjtxUdp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*path):
    with open(os.path.join(ROOT, *path), encoding="utf-8") as f:
        return f.read()


def test_nothing_is_shared_with_procyon():
    assert identity.PORT != 8073
    assert COOKIE != "procyon_session"
    assert os.path.basename(system.data_dir()).lower() == "procyon-inno"
    assert "KR1TTR" not in identity.RELEASES_URL and identity.REPO in newversion.USER_AGENT
    assert WsjtxUdp().ident == "Procyon-inno"


def test_the_mac_app_agrees_with_identity_py():
    launcher, build = read("packaging", "macos", "launcher.swift"), read("packaging", "macos", "build.sh")
    assert re.search(r"^let port = (\d+)", launcher, re.M)[1] == str(identity.PORT)
    assert f'let appName = "{identity.APP_NAME}"' in launcher
    assert f"Library/Logs/{identity.APP_NAME}/" in launcher
    assert f'NAME="{identity.APP_NAME}"' in build
    assert "org.procyon.ft8" not in build


def test_a_running_copy_is_recognised_by_its_page_title():
    assert f"<title>{identity.APP_NAME}</title>" in read("procyon", "web", "index.html")


def test_exported_logs_name_the_program_correctly():
    m = re.search(r"<programid:(\d+)>(\S+) ", Logbook.HEADER)
    assert m[2] == identity.APP_NAME and int(m[1]) == len(m[2])


def test_no_other_folder_is_moved_into_place():
    """Procyon moves an old "skywave" folder on first start; this copy must leave it alone."""
    from procyon import server
    assert not hasattr(server, "migrate_old_data")
