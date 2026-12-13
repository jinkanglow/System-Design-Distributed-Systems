"""Install local skills without replacing existing files unless explicitly requested."""
import argparse, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def install(target,overwrite=False):
    dest=Path(target).resolve()/'.claude'/'skills';dest.mkdir(parents=True,exist_ok=True)
    installed=[];skipped=[]
    for skill in sorted((ROOT/'skills').iterdir()):
        if not skill.is_dir():continue
        out=dest/skill.name
        if out.exists() and not overwrite:skipped.append(skill.name);continue
        if out.exists():shutil.rmtree(out)
        shutil.copytree(skill,out);installed.append(skill.name)
    return installed,skipped
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('project');p.add_argument('--overwrite',action='store_true');a=p.parse_args()
    installed,skipped=install(a.project,a.overwrite);print('Installed:',len(installed),'Skipped existing:',len(skipped));print('Skipped:',', '.join(skipped))
