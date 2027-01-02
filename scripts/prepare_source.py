from pathlib import Path
from zipfile import ZipFile

ARCHIVE = Path("nobet-defteri-ios-hazirlik.zip")
OUTPUT = Path("www/index.html")
OLD_A = """ let last='',busy=false;
 async function sync(){
  const su=load('water',{});
  const sig=JSON.stringify([tasks,end,warnMin,days,types,su.every,su.next,load('ezan',[])]);
  if(busy||sig===last)return;busy=true;
  try{
   let p=await LN.checkPermissions();if(p.display!=='granted')p=await LN.requestPermissions();
   if(p.display!=='granted')return;
   const now=Date.now(),list=[];
"""
NEW_A = """ let last='',busy=false,permissionBlocked=false;
 async function sync(){
  const su=load('water',{});
  const sig=JSON.stringify([tasks,end,warnMin,days,types,su.every,su.next,load('ezan',[])]);
  if(busy||sig===last)return;busy=true;
  try{
   const now=Date.now(),list=[];
"""
OLD_B = """   list.sort((a,b)=>a.at-b.at);
   const old=await LN.getPending();if(old.notifications.length)await LN.cancel({notifications:old.notifications.map(n=>({id:n.id}))});
   if(list.length)await LN.schedule({notifications:list.slice(0,60).map((n,i)=>({id:i+1,title:n.title,body:n.body,...(window.Capacitor.getPlatform()==='ios'?{sound:'default'}:{}),schedule:{at:new Date(n.at),allowWhileIdle:true}}))});
   last=sig;
"""
NEW_B = """   list.sort((a,b)=>a.at-b.at);
   const old=await LN.getPending();if(old.notifications.length)await LN.cancel({notifications:old.notifications.map(n=>({id:n.id}))});
   if(!list.length){last=sig;return;}
   if(permissionBlocked)return;
   let p=await LN.checkPermissions();if(p.display!=='granted')p=await LN.requestPermissions();
   if(p.display!=='granted'){permissionBlocked=true;last=sig;return;}
   await LN.schedule({notifications:list.slice(0,60).map((n,i)=>({id:i+1,title:n.title,body:n.body,...(window.Capacitor.getPlatform()==='ios'?{sound:'default'}:{}),schedule:{at:new Date(n.at),allowWhileIdle:true}}))});
   last=sig;
"""

def main():
    with ZipFile(ARCHIVE) as z:
        html = z.read("www/index.html").decode("utf-8")
    if html.count(OLD_A) != 1 or html.count(OLD_B) != 1:
        raise SystemExit("Kaynak HTML beklenen bildirim kodunu içermiyor; otomatik düzeltme durduruldu.")
    html = html.replace(OLD_A, NEW_A).replace(OLD_B, NEW_B)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(html, encoding="utf-8")
    print(f"Hazırlandı: {OUTPUT}")

if __name__ == "__main__":
    main()
