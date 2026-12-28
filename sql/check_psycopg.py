import sys
print("Python path:", sys.executable)
print("Sys path:")
for p in sys.path:
    print(" ", p)

# Check if psycopg2 exists
import os
site_packages = os.path.join(os.path.dirname(sys.executable), 'Lib', 'site-packages')
print("\nSite-packages:", site_packages)
if os.path.exists(site_packages):
    files = os.listdir(site_packages)
    psycopg2_files = [f for f in files if 'psycopg' in f.lower()]
    print("Psycopg2 related files:", psycopg2_files)