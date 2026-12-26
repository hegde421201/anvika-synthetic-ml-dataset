"""Read-only verification of publication bytes, allowlists, links and Git data blobs."""
from pathlib import Path
from collections import Counter
import argparse,csv,hashlib,json,re,subprocess,sys
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[1]
ROOTS=('data/phase-0.1/synthetic/small/','data/phase-0.1/mathematical/small/','data/phase-0.1/ground_truth/small/','data/phase-0b/small/')
PRIVATE_PATTERN=r'\b[A-Za-z]:[\\/]|/(?:Users|home|tmp)/|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|AKIA[0-9A-Z]{16}|glpat-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}'
TEXT_FORMATS={'.md','.py','.txt','.json','.csv','.toml','.yaml','.yml'}

def sha256(path):
    result=hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda:handle.read(1024*1024),b''):result.update(block)
    return result.hexdigest()

def require(condition,message):
    if not condition:raise ValueError(message)

def public_files(root):
    return {p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts}

def local_links(root,files):
    count=0
    for name,p in files.items():
        if p.suffix!='.md':continue
        text=p.read_text(encoding='utf-8')
        for target in re.findall(r'\[[^\]\n]*\]\(([^)]+)\)',text):
            target=target.strip().strip('<>');parsed=urlsplit(target)
            if parsed.scheme or parsed.netloc:continue
            destination=(p.parent/unquote(parsed.path)).resolve() if parsed.path else p.resolve()
            require(destination.is_relative_to(root.resolve()),'Link escapes publication: '+name)
            require(destination.exists(),'Broken local documentation target in '+name+': '+target)
            if parsed.fragment and destination.suffix=='.md':
                anchors={re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in re.findall(r'^#{1,6}\s+(.+)$',destination.read_text(encoding='utf-8'),re.M)}
                require(unquote(parsed.fragment) in anchors,'Broken documentation anchor in '+name)
            count+=1
    return count

def git_check(root,expected,data):
    def git(*args,**kwargs):return subprocess.run(['git','-C',str(root),*args],capture_output=True,check=False,**kwargs)
    ignored=git('check-ignore','--no-index','--stdin',input=('\n'.join(data)+'\n').encode())
    require(ignored.returncode==1 and not ignored.stdout,'Approved data is ignored or Git check failed')
    tracked=git('ls-files','-z');require(tracked.returncode==0,'Not a local Git repository')
    paths={p.decode() for p in tracked.stdout.split(b'\0') if p}
    require(paths==set(expected),'Tracked file inventory differs from public allowlist')
    process=subprocess.Popen(['git','-C',str(root),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        for name,digest in data.items():
            process.stdin.write((':'+name+'\n').encode());process.stdin.flush();header=process.stdout.readline().split()
            require(len(header)==3 and header[1]==b'blob','Missing staged data blob: '+name)
            blob=process.stdout.read(int(header[2]));require(process.stdout.read(1)==b'\n','Invalid Git batch separator')
            require(hashlib.sha256(blob).hexdigest()==digest,'Staged data bytes changed: '+name)
        process.stdin.close();require(process.wait(timeout=30)==0,'Git object inspection failed')
    finally:
        if process.poll() is None:process.kill()
    return {'approved_data_eligible':len(data),'tracked_files':len(paths),'staged_data_hashes_match':True}

def source_check(source,manifest):
    expected={}
    specs=[('phase-0.1','reports/small/manifest.json'),('phase-0b','reports/phase0b/manifest.json')]
    for identity,name in specs:
        path=source/name;approved=json.loads(path.read_text(encoding='utf-8'));summary=next(s for s in manifest['source_datasets'] if s['id']==identity)
        require(sha256(path)==summary['approved_manifest_sha256'],'Approved manifest identity changed: '+identity)
        base=approved.get('output_directory',approved.get('configuration',{}).get('output_directory'))
        require(len(approved['files'])==summary['file_count'],'Approved source count changed')
        for item in approved['files']:
            relative=(Path(base)/item['path']).as_posix();p=source/relative
            require(p.stat().st_size==item['bytes'] and sha256(p)==item['sha256'],'Original approved data changed: '+relative)
            expected[relative]=(item['bytes'],item['sha256'])
    actual={f['path']:(f['bytes'],f['sha256']) for f in manifest['files']}
    require(actual==expected,'Publication differs from approved source inventory')
    return len(expected)

def verify(root=ROOT,upload=False,rows=False,git=False,source=None):
    root=Path(root).resolve();manifest=json.loads((root/'publication-manifest.json').read_text(encoding='utf-8'));allow=json.loads((root/'publication-files.json').read_text(encoding='utf-8'))
    files=public_files(root);expected=allow['kaggle_files'] if upload else allow['repository_files']
    require(set(files)==set(expected),'Unexpected or missing public files: '+str(sorted(set(files)^set(expected))[:8]))
    entries=manifest['files'];require(len(entries)==manifest['file_count']==497,'Expected exactly 497 approved data files')
    require(len({f['path'] for f in entries})==497,'Duplicate manifest paths')
    require(Counter(f['source_dataset'] for f in entries)=={'phase-0.1':443,'phase-0b':54},'Incorrect phase counts')
    require({n for n in files if n.startswith('data/')}=={f['path'] for f in entries},'Data inventory changed')
    privacy=re.compile(PRIVATE_PATTERN);text_scanned=0;parquet_scanned=0
    for name,p in files.items():
        require(p.name.lower() not in {'kaggle.json','.env','id_rsa','id_ed25519','.netrc','.pypirc'},'Credential-like file: '+name)
        require(p.suffix.lower() not in {'.ipynb','.xml','.log','.pem','.p12','.pfx','.zip','.pyc'},'Excluded file type: '+name)
        if p.suffix in TEXT_FORMATS or p.name in {'.gitignore','.gitattributes'}:
            require(not privacy.search(p.read_text(encoding='utf-8')),'Sensitive marker or absolute local path in '+name);text_scanned+=1
    for f in entries:
        name=f['path'];require(name.startswith(ROOTS) and '..' not in Path(name).parts,'Unapproved data root')
        p=root/name;require(p.stat().st_size==f['bytes'] and sha256(p)==f['sha256'],'Data content changed: '+name)
        require(f['format']==p.suffix[1:],'Format mismatch: '+name)
        if rows and f['format']=='csv':
            with p.open(encoding='utf-8',newline='') as handle:reader=csv.reader(handle);next(reader);actual=sum(1 for _ in reader)
            require(actual==f['rows'],'CSV row count mismatch: '+name)
        if rows and f['format']=='parquet':
            import pyarrow as pa
            import pyarrow.compute as pc
            import pyarrow.parquet as pq
            table=pq.ParquetFile(p);require(table.metadata.num_rows==f['rows'],'Parquet row count mismatch: '+name)
            strings=[field.name for field in table.schema_arrow if pa.types.is_string(field.type) or pa.types.is_large_string(field.type)]
            if strings:
                for batch in table.iter_batches(batch_size=16384,columns=strings):
                    for column in batch.columns:require(not pc.any(pc.fill_null(pc.match_substring_regex(column,PRIVATE_PATTERN),False)).as_py(),'Sensitive Parquet marker in '+name)
            parquet_scanned+=1
    require(sum(f['bytes'] for f in entries)==manifest['total_data_bytes'],'Total data size mismatch')
    metadata=json.loads((root/'dataset-metadata.json').read_text(encoding='utf-8'))
    require(metadata['id']=='hegde421201/anvika-synthetic-ml-dataset' and metadata['licenses']==[{'name':'CC-BY-4.0'}],'Unconfirmed publication metadata')
    result={'status':'passed','data_files':497,'phase01_files':443,'phase0b_files':54,'data_bytes':manifest['total_data_bytes'],'public_files':len(files),'public_bytes':sum(p.stat().st_size for p in files.values()),'all_data_hashes_match':True,'format_counts':dict(Counter(f['format'] for f in entries)),'local_documentation_links_checked':local_links(root,files),'text_files_scanned':text_scanned,'parquet_string_tables_scanned':parquet_scanned,'row_counts_checked':rows,'upload_mode':upload}
    if source is not None:result['approved_source_files_verified_unchanged']=source_check(Path(source),manifest)
    if git:result['git']=git_check(root,expected,{f['path']:f['sha256'] for f in entries})
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--upload',action='store_true');parser.add_argument('--rows',action='store_true');parser.add_argument('--git',action='store_true');parser.add_argument('--source',type=Path)
    args=parser.parse_args()
    try:print(json.dumps(verify(upload=args.upload,rows=args.rows,git=args.git,source=args.source),indent=2))
    except (ValueError,OSError,ImportError) as error:print('Verification failed: '+str(error),file=sys.stderr);raise SystemExit(1)
if __name__=='__main__':main()
