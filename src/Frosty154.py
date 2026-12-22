"""Frosty154 1.5.2. Local, reversible setup for MSFS 2024 on Windows."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from datetime import datetime
import os, json, stat, queue, threading, tempfile
import packages as pkg

TITLES = {pkg.APP:'Frosty154 EFB', pkg.NEW:'Frosty154 Tu-154M snow and glass'}

def plain(path):
    if path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError('Linked files or folders are unsupported: '+str(path))

def validate(folder, name):
    plain(folder)
    for item in folder.rglob('*'):
        plain(item)
    meta = json.loads((folder/'manifest.json').read_bytes())
    if (meta.get('creator')!='IKI_SIMOPS' or meta.get('title')!=TITLES[name]
        or meta.get('package_version') not in ('1.5.1','1.5.2')):
        raise ValueError('Unrecognized package. Nothing moved: '+str(folder))
    files={p.relative_to(folder).as_posix():p.stat().st_size for p in folder.rglob('*') if p.is_file() and p!=folder/'layout.json'}
    listed={item['path']:item['size'] for item in json.loads((folder/'layout.json').read_bytes())['content']}
    if files!=listed or 'manifest.json' not in files:
        raise ValueError('Package contents differ from layout. Inspect '+str(folder))

def run(source, install, progress=print):
    if os.name!='nt':raise OSError('Windows required')
    root=Path(source).absolute()
    if root.name.lower()!='community' or not root.is_dir() or root.resolve()!=root:
        raise ValueError('Select a local, non-linked Community folder.')
    plain(root)
    existing=[n for n in TITLES if os.path.lexists(root/n)]
    if existing and len(existing)!=2:raise ValueError('Incomplete pair. Inspect both Frosty154 folders first.')
    if not install and not existing:raise ValueError('No Frosty154 packages installed here.')
    for n in existing:validate(root/n,n)
    if install:
        base=pkg.locate(root)
        plain(base)
        if (base/pkg.MODEL).resolve()!=base/pkg.MODEL:raise ValueError('Aircraft model path is linked.')
    work=Path(tempfile.mkdtemp(prefix='Frosty154-'+datetime.now().strftime('%Y%m%d-%H%M%S')+'-',dir=root.parent))
    old=work/'Previous'; new=work/'Build'
    if install:
        progress('Building the aircraft visuals and EFB locally. Please wait...')
        pkg.build(root,new)
        for n in TITLES:validate(new/n,n)
        for p in (new/pkg.NEW/pkg.MODEL).glob('*.xml'):
            pkg.check('FSDT_GSX_DEICING_STATE' in p.read_text(encoding='utf-8'),'GSX check failed')
    progress('Checking package folders...')
    moved=[];added=[]
    try:
        if existing:
            old.mkdir()
            for n in existing:
                validate(root/n,n)
                (root/n).rename(old/n)
                moved.append(n)
        if install:
            for n in TITLES:
                (new/n).rename(root/n)
                added.append(n)
    except Exception as exc:
        for n in reversed(added):
            (root/n).rename(new/n)
        for n in reversed(moved):
            (old/n).rename(root/n)
        raise RuntimeError('Operation interrupted. Check '+str(work)) from exc
    if install:new.rmdir()
    if not existing:work.rmdir()
    return ('Installed 1.5.2.' if install else 'Uninstalled.')+('\nPrevious files saved outside Community:\n'+str(old) if existing else '')

def ui():
    import tkinter as tk
    from tkinter import filedialog,messagebox
    win=tk.Tk();win.title('Frosty154   /   Setup 1.5.2   /   Windows x64');win.configure(bg='#091827')
    win.iconbitmap(str(Path(__file__).with_suffix('.ico')))
    win.geometry('740x490');win.minsize(660,450)
    def label(t,size,color):
        w=tk.Label(win,text=t,font=('Segoe UI',size),fg=color,bg='#091827',wraplength=640,justify='left',anchor='w')
        w.pack(fill='x',padx=28,pady=5);return w
    label('FROSTY154    /    TU-154M',21,'#6ce5d6')
    label('Close MSFS before continuing. Previous packages are moved outside Community for recovery.',11,'white')
    label('Community folder    /    Click the path to change it',10,'#b0c9de')
    try:path=str(pkg.detect())
    except (ValueError,OSError):path=''
    location=label(path or 'Select Community...',10,'#6ce5d6');location.config(cursor='hand2')
    status=label('Requires TCPlanes Tu-154M 0.10.0 for installation.',10,'white')
    events=queue.Queue();buttons=[];busy=False
    def choose(event):
        nonlocal path
        if busy:return
        selected=filedialog.askdirectory(mustexist=True,title='Select Community')
        if selected:path=selected;location.config(text=path)
    def work(src,install):
        try:events.put(('done',run(src,install,lambda t:events.put(('info',t)))))
        except Exception as e:events.put(('error',str(e)))
    def poll():
        nonlocal busy
        while not events.empty():
            code,text=events.get()
            status.config(text=text)
            if code!='info':
                busy=False
                for b in buttons:b.config(state='normal')
                if code=='error':messagebox.showerror('Frosty154',text)
                return
        win.after(200,poll)
    def go(install):
        nonlocal busy
        if busy:return
        if not path:choose(None)
        if not path:return
        action='Install' if install else 'Uninstall'
        if not messagebox.askokcancel(action,'Confirm MSFS is closed.\n'+action+' Frosty154 in:\n'+path+'\n\nExisting Frosty154 1.5.1 or 1.5.2 folders will be moved to a recovery folder beside Community.'):return
        busy=True
        for b in buttons:b.config(state='disabled')
        threading.Thread(target=work,args=(path,install)).start();win.after(200,poll)
    location.bind('<Button-1>',choose)
    footer=tk.Frame(win,bg='#091827');footer.pack(side='bottom',fill='x',padx=28,pady=18)
    for name,flag in [('Install',True),('Uninstall',False)]:
        b=tk.Button(footer,text=name,command=lambda f=flag:go(f),bg='#6ce5d6' if flag else '#dce9f4',fg='#091827',relief='flat',font=('Segoe UI',12,'bold'),width=15,pady=7)
        b.pack(side='left',padx=5);buttons.append(b)
    label('Created by Irakli Bazadze / IKI_SIMOPS with assistance from ChatGPT (OpenAI).',9,'#b0c9de')
    win.protocol('WM_DELETE_WINDOW',lambda:None if busy else win.destroy())
    win.mainloop()

if __name__=='__main__':ui()
