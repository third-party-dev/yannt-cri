'''
def register(subparsers):
    p = subparsers.add_parser("foo", help="Foo command")
    p.add_argument("--x", type=int, required=True)
    p.set_defaults(func=run)

def run(args):
    print(args.x * 2)
'''

from thirdparty.yannt.cri.cli.registry import get_commands, load_entrypoint_plugins

def register_cri(subparsers):
    cri_parser = subparsers.add_parser("cri", help="cri command")
    cri_parser.add_argument("--breakpoint",
        dest="breakpoint",
        action="store_true",
        help="breakpoint() after operation"
    )
    cri_subparser = cri_parser.add_subparsers(dest="cri_command", required=True)


    # Load the entrypoints
    load_entrypoint_plugins("yannt_cri_command")

    # Load plugins
    for registrar in get_commands():
        registrar(cri_subparser)

# def run(args):
#     print("Running safetensors_parser command")