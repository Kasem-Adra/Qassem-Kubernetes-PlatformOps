from platformops.cli.main import build_parser


def test_parser():
    parser = build_parser()
    assert parser
