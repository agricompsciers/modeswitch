import os, subprocess

def launch_app(path, args=()):
    subprocess.Popen([os.path.expandvars(path), *args])