"""Runs one case inside the case container (SPEC §6.2 step 4): python3 -I -S /ci/run_candidate.py /cand MODULE FUNC
ARGS_JSON. Imports toy.MODULE from the read-only candidate tree, calls FUNC(*ARGS), prints the result as one JSON line.
An exception prints its type name only (never a message or a traceback) and exits 1."""
import json
import os
import signal
import sys


def main(argv):
    # PID 1 of the container: the kernel ignores SIGTERM for it unless it has a handler. The harness's timeout
    # sends SIGTERM at 40 s (docker run forwards it); exiting then ends the container, every process it holds
    # (a fork bomb, a detached daemon) killed with it, instead of waiting for the SIGKILL 5 s later.
    signal.signal(signal.SIGTERM, lambda *_: os._exit(143))
    cand, module, func, args = argv[1], argv[2], argv[3], json.loads(argv[4])
    sys.path.insert(0, cand)
    try:
        mod = __import__(f"toy.{module}", fromlist=[func])
        result = getattr(mod, func)(*args)
        print(json.dumps(result, sort_keys=True))
    except BaseException as e:  # noqa: BLE001 (the verdict is the exit code and the type name)
        print(json.dumps({"error": type(e).__name__}))
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv)
