"""Stage a new filing outside Git. Requires Python 3.10+, PyMuPDF and curl.
Usage: python import-spacex.py URL PRIVATE_DIRECTORY --origin 'Agency' --title 'Record'
Review every new file before publication. Does not commit or alter existing PDFs.
"""
import argparse,datetime,hashlib,json,os,re,subprocess,tempfile,urllib.parse
from pathlib import Path
import fitz

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url')
    parser.add_argument('directory',type=Path)
    for field in ['origin','title','document-date','filing-date','filename','sonris']:
        parser.add_argument('--'+field,required=field in ('origin','title'))
    args=parser.parse_args()
    dest=args.directory.resolve()
    if any((p/'.git'/'HEAD').exists() or (p/'.git').is_file() for p in [dest,*dest.parents]):
        parser.error('Use a private staging directory outside Git.')
    dest.mkdir(mode=0o700,parents=True,exist_ok=True)
    url=args.url
    drive=re.fullmatch(r'https://drive.google.com/file/d/([\w-]+)/.*',url)
    if drive:
        url='https://drive.usercontent.google.com/download?id='+drive[1]+'&export=download'
    with tempfile.TemporaryDirectory(dir=dest) as td:
        p=Path(td)/'input'
        headers=Path(td)/'headers'
        subprocess.run(['curl','--proto','=https','-fsSL','--retry','2','--max-time','600',
                        '-D',str(headers),'-o',str(p),'--',url],check=True)
        b=p.read_bytes()
        if not b.startswith(b'%PDF-') or b'%%EOF' not in b[-2048:]:
            raise ValueError('Invalid or incomplete PDF')
        with fitz.open(stream=b,filetype='pdf') as doc:
            if doc.is_repaired or doc.needs_pass or not len(doc):
                raise ValueError('File requires manual validation')
            for page in doc:
                page.get_pixmap(matrix=fitz.Matrix(.15,.15))
            digest=hashlib.sha256(b).hexdigest()
            target=dest/(digest+'.pdf')
            if target.exists():
                if target.read_bytes()!=b:
                    raise ValueError('Content mismatch at existing path')
            else:
                os.link(p,target)
            names=re.findall(r'(?i)filename="?([^";\r\n]+)',headers.read_text(errors='replace'))
            filename=args.filename or (names[-1] if names else None if drive else urllib.parse.unquote(Path(urllib.parse.urlsplit(url).path).name))
            row=dict(vars(args),directory=str(dest),filename=filename,sha256=digest,bytes=len(b),
                     utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pages=len(doc),
                     embedded=doc.metadata,status='Private • review required')
            with (dest/'retrievals.jsonl').open('a') as log:
                log.write(json.dumps(row)+'\n')
            print(target)
if __name__=='__main__':
    os.umask(0o077)
    main()
