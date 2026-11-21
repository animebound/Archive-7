H=r"C:\Users\Kevin\Desktop\Archive 7\Archive 7 Lobby\_tools\hd"
LOG=[]
for th in THEMES:
    exec(open(H+r"\boot.py").read()); exec(open(H+r"\cannon.py").read()); exec(open(H+"\\c_"+th+".py").read())
    LOG.append((th,R["tris"],max(R["parts"],key=lambda p:p[1])))
open(H+r"\cannon_log.txt","w").write(repr(LOG))
