from pathlib import Path
import hashlib,sys,zipfile
base=Path(__file__).resolve().parent;dest=Path(sys.argv[1]) if len(sys.argv)>1 else base/'restored'
lines=[x.split('  ',1) for x in (base/'Volumes.sha256').read_text('utf8').splitlines()]
for sha,name in lines:
 p=base/name;assert p.is_file() and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==sha,name
with zipfile.ZipFile(base/'BB-0561_00_Core.zip') as z:z.extractall(dest.parent)
for sha,name in lines[1:]:
 with zipfile.ZipFile(base/name) as z:z.extractall(dest.parent)
root=dest.parent/'BB-0561';ref={}
for line in (root/'SHA256SUMS.txt').read_text('utf8').splitlines():
 sha,name=line.split('  ',1);ref[name]=sha
for name,sha in ref.items():
 p=root/name;assert p.is_file() and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==sha,name
print('RESTORED',len(ref),'files',root)
