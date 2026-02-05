import argparse
from thirdparty.yannt.cri.cli.registry import get_commands, load_entrypoint_plugins

def main():
    # Create parent parser
    parser = argparse.ArgumentParser(prog="yannt_cri")
    subparsers = parser.add_subparsers(dest="yannt_cri_command", required=True)

    # Load the entrypoints
    load_entrypoint_plugins("yannt_cri_command")

    # Load plugins
    for registrar in get_commands():
        registrar(subparsers)

    args = parser.parse_args()
    args.func(args)