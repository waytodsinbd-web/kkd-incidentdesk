import pytest

from incidentdesk import __version__
from incidentdesk.cli import build_parser, cmd_serve, main


def test_version_prints_and_exits(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])

    assert exc.value.code == 0
    captured = capsys.readouterr()
    assert captured.out == f"incidentdesk {__version__}\n"
    assert captured.err == ""


def test_serve_still_parses():
    args = build_parser().parse_args(["serve", "--port", "9000"])
    assert args.func is cmd_serve
    assert args.port == 9000
