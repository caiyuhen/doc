import subprocess, sys
r = subprocess.run([sys.executable, "-c", "print('OK')"], capture_output=True, text=True)
print("child_stdout=", repr(r.stdout), "child_returncode=", r.returncode)
