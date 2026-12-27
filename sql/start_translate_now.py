import subprocess
import time

subprocess.Popen([
    'C:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python314\\python.exe',
    'D:/d/sql/translate_concepts.py'
], stdout=open('D:/d/sql/translate_launch.log', 'w'), stderr=subprocess.STDOUT)

time.sleep(3)