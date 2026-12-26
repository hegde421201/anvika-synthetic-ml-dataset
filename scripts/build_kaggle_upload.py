"""Copy an exact public allowlist to a new clean folder. Never upload or overwrite."""
from pathlib import Path
import argparse,json,shutil,sys
sys.dont_write_bytecode=True
from verify_publication import ROOT,verify,sha256

def build(output):
    verify();output=Path(output).resolve();root=ROOT.resolve()
    if output.exists():raise ValueError('Destination exists; use a new output folder')
    if output.is_relative_to(root) or root.is_relative_to(output):raise ValueError('Use a separate sibling upload directory')
    allow=json.loads((root/'publication-files.json').read_text(encoding='utf-8'));output.mkdir(parents=True)
    for name in allow['kaggle_files']:
        source=root/name;destination=output/name;destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,destination)
        if sha256(source)!=sha256(destination):raise ValueError('Upload copy changed: '+name)
    result=verify(output,upload=True);result['matches_public_repository_upload_allowlist']=True;return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    try:print(json.dumps(build(args.output),indent=2))
    except (ValueError,OSError) as error:print('Upload preparation failed: '+str(error),file=sys.stderr);raise SystemExit(1)
