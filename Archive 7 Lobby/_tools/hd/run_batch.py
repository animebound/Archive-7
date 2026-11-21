import traceback,time
H=r"C:\Users\Kevin\Desktop\Archive 7\Archive 7 Lobby\_tools\hd"
LP=H+r"\batch_log.txt"
open(LP,"w").write("")
for name in JOBS:
    t=time.time()
    try:
        exec(open(H+r"\boot.py").read()); exec(open(H+r"\room.py").read()); exec(open(H+"\\"+name+".py").read())
        msg=f"{name} OK {int(time.time()-t)}s tris={R['tris']} max={max(R['parts'],key=lambda p:p[1])} tex={R.get('tex')}\n"
    except Exception as e:
        msg=f"{name} FAIL {traceback.format_exc()[-900:]}\n"
    open(LP,"a").write(msg)
