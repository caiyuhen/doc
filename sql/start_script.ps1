$pythonPath = "C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe"
$scriptPath = "D:\d\sql\translate_concepts.py"
Start-Process $pythonPath -ArgumentList $scriptPath -WorkingDirectory $scriptPath -NoNewWindow -Wait:$false
