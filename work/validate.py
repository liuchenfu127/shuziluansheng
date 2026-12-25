import subprocess,pathlib
p=pathlib.Path.cwd()
try:
 r=subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-crash-reporter','--no-first-run','--disable-background-networking','--enable-unsafe-swiftshader','--use-angle=swiftshader','--user-data-dir='+str(p/'work/cprofile'),'--window-size=1400,850','--screenshot='+str(p/'work/check.png'),(p/'outputs/Twin.html').as_uri()],capture_output=True,timeout=32)
 print(r.returncode,r.stderr[-450:])
except Exception as e:print(e)
