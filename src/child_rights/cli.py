import json,sys
from .core import CONFIG,analyze,demo,grafico,note_text
from .server import serve
def _print(r,lang):
    print(json.dumps(r,indent=2,ensure_ascii=False))
    for code in r["notes"]: print("- "+note_text(code,lang if lang in ("en","pt","es") else "en"))
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    cmd=args[0] if args else "demo"
    lang=args[args.index("--lang")+1] if "--lang" in args else "en"
    try:
        if cmd in ("--version","version"): print(f"ara{CONFIG['n']} 1.0.0")
        elif cmd=="demo":
            d=demo();print(json.dumps(d["input"],indent=2,ensure_ascii=False));_print(d["result"],lang)
        elif cmd in (CONFIG["cmd"],"analyze"):
            files=[x for x in args[1:] if not x.startswith("--") and x!=lang]
            if not files: print(f"usage: ara{CONFIG['n']} {CONFIG['cmd']} <file.json>",file=sys.stderr);return 2
            with open(files[0],encoding="utf-8") as f: _print(analyze(json.load(f)),lang)
        elif cmd=="grafico":
            out=args[1] if len(args)>1 else "assets/grafico.svg"
            with open(out,"w",encoding="utf-8",newline="\n") as f: f.write(grafico())
            print(out)
        elif cmd=="serve":
            serve(int(args[args.index("--port")+1]) if "--port" in args else None)
        else:
            print("commands: demo | "+CONFIG["cmd"]+" <file.json> | grafico [path] | serve [--port N] | --version",file=sys.stderr);return 2
    except (ValueError,OSError,json.JSONDecodeError) as exc:
        print(f"error: {exc}",file=sys.stderr);return 1
    return 0
