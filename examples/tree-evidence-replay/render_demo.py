"""Optional captioned video export. Requires pillow and ffmpeg."""
import csv, subprocess, tempfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parent
rows=list(csv.DictReader((root/"results/all_samples.csv").open()))
W,H=1280,720
BG="#111e2b"; FG="#ecf4f3"; SUB="#b0c6cb"; TEAL="#70dbc5"; RED="#ff907b"; GOLD="#ffd28b"
def font(size,b=False):
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf", size)
def base(n,title,subtitle):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    d.text((64,30),"TREE INVENTORY  /  SYNTHETIC EVIDENCE REPLAY",font=font(20,True),fill=TEAL)
    d.text((64,88),title,font=font(44,True),fill=FG)
    d.text((64,151),subtitle,font=font(26),fill=SUB)
    d.line((64,655,1216,655),fill="#496173",width=2)
    d.text((64,676),"Civilian tree inventory  •  software fixture, not field validation",font=font(18),fill=SUB)
    d.text((1150,676),f"{n:02d}/06",font=font(18),fill=SUB)
    return im,d
def line(d,x,y,t,c=FG,size=28,b=False):
    d.text((x,y),t,font=font(size,b),fill=c)
def badge(d,x,y,label,c):
    d.rounded_rectangle((x,y,x+490,y+100),radius=15,fill="#233546")
    line(d,x+20,y+15,label,c,31,True)
def timeline(d,show):
    x0=100;y=300; scale=104
    d.line((x0,y,x0+10*scale,y),fill=SUB,width=4)
    for i in range(11):
        x=x0+i*scale;d.line((x,y-8,x,y+8),fill=SUB,width=2)
        line(d,x-6,y+15,str(i),SUB,19)
    for t,rev,label,c,ytext in [(5,"r2","Withdraw",TEAL,210),(7,"r1","Late release 304 mm",RED,385)]:
        if t>show:continue
        x=x0+t*scale
        d.ellipse((x-12,y-12,x+12,y+12),fill=c)
        d.line((x,y,x,ytext+36 if ytext<y else ytext),fill=c,width=3)
        line(d,x-130,ytext,rev+"  "+label,c,22,True)
    d.line((x0+10*scale,y-50,x0+10*scale,y+100),fill=GOLD,width=3)
    line(d,1000,215,"cutoff T",GOLD,24,True)
def finish(im,path): im.save(path)
with tempfile.TemporaryDirectory() as tmp:
    td=Path(tmp); scenes=[]
    im,d=base(1,"A withdrawn tree reappears.","Failure case: revision 1 was acquired at 1 s, but published at 7 s.")
    timeline(d,10)
    line(d,90,494,"A later revision had already withdrawn the same tree.",FG,29,True)
    line(d,90,545,"A delivery-order map incorrectly resurrects it at cutoff.",RED,28)
    scenes.append((im,14))
    im,d=base(2,"Same events, two policies.","At 5 s, revision 2 withdraws the tree. At 7 s, revision 1 arrives.")
    timeline(d,10)
    badge(d,70,470,"Baseline: A = 304 mm",RED)
    line(d,91,529,"Accepts most recent delivery",SUB,19)
    badge(d,680,470,"Revision-aware: absent",TEAL)
    line(d,701,529,"Rejects older state revision",SUB,19)
    scenes.append((im,16))
    im,d=base(3,"Make the contract explicit.","Both policies use the same stream and a 10 s publication cutoff.")
    for i,(a,b) in enumerate([("Acquisition time","When evidence was obtained"),("Publication time","When the record became visible"),("Revision","Which state supersedes earlier state"),("Withdrawal","An explicit valid state, not a missing number")]):
        y=221+i*92;line(d,80,y,a,TEAL,29,True);line(d,490,y,b,FG,29)
    line(d,80,600,"Neither policy can access the synthetic reference diameter.",GOLD,25)
    scenes.append((im,15))
    im,d=base(4,"All 12 paired scenarios.","Exact snapshot match, not just the number of released records.")
    for i,r in enumerate(rows):
        col=i//6; j=i%6; x=65+col*600;y=214+64*j
        line(d,x,y,r["case"].replace("_"," "),FG,21)
        for k,field in enumerate(["baseline_matches","revised_matches"]):
            ok=r[field]=="1"; line(d,x+360+95*k,y,"PASS" if ok else "FAIL",TEAL if ok else RED,17,True)
    line(d,420,190,"Base",SUB,15);line(d,515,190,"Rev",SUB,15)
    line(d,1020,190,"Base",SUB,15);line(d,1115,190,"Rev",SUB,15)
    line(d,65,612,"All input events and snapshots are included in the CSVs.",SUB,22)
    scenes.append((im,20))
    im,d=base(5,"Correct state ≠ correct diameter.","Exact state agreement across 12 deliberately constructed unit scenarios.")
    for k,(label,count,c) in enumerate([("Latest delivery",sum(int(r["baseline_matches"]) for r in rows),GOLD),("Revision-aware",sum(int(r["revised_matches"]) for r in rows),TEAL)]):
        y=244+k*130;line(d,75,y,label,FG,25,True);d.rounded_rectangle((395,y,1115,y+50),8,fill="#304354");d.rounded_rectangle((395,y,395+720*count/12,y+50),8,fill=c);line(d,1132,y+6,f"{count}/12",c,26,True)
    line(d,75,540,"Correct released measurements: 6 vs 7; expected 7.",FG,28)
    line(d,75,594,"A stale release can inflate that count without being valid.",GOLD,25)
    scenes.append((im,13))
    im,d=base(6,"What is still unresolved?","This software fixture is not a flight, metrology, or autonomy benchmark.")
    line(d,75,230,"Both policies retain a newer but wrong estimate: 340 mm.",RED,28,True)
    line(d,75,295,"Stable identities and reliable revision numbers are assumed.",FG,26)
    line(d,75,350,"No LiDAR, association, estimator, or flight dynamics tested.",FG,26)
    d.rounded_rectangle((75,455,1200,575),10,fill="#233546")
    line(d,100,470,"REPRODUCE",TEAL,21,True);line(d,100,512,"sh reproduce.sh",FG,35,True)
    line(d,75,615,"Pick any row and explain the cutoff result from its events.",SUB,24)
    scenes.append((im,12))
    manifest=[]
    for i,(im,sec) in enumerate(scenes):
        p=td/f"{i}.png";finish(im,p);manifest.extend([f"file '{p}'",f"duration {sec}"])
    manifest.append(f"file '{td/f'{len(scenes)-1}.png'}'")
    concat=td/"concat.txt";concat.write_text("\n".join(manifest))
    subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error","-f","concat","-safe","0","-i",str(concat),"-t","90","-r","24","-pix_fmt","yuv420p","-c:v","libx264","-crf","19","-movflags","+faststart",str(root.parent/"tree-evidence-replay-90s.mp4")],check=True)
