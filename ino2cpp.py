"""scripts/process_ino/process_ino.py launcher"""
import runpy as rpy

_PATH = "scripts/process_ino/process_ino.py"

if __name__ == "__main__":
    # Running as program
    import sys
    rpy.run_path(_PATH, run_name="__main__", init_globals={"__prog__": sys.argv[0]})
else:
    # Running as module
    g = rpy.run_path(_PATH, run_name="process_ino.py")
    globals().update(g)