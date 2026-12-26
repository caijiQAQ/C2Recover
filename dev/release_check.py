"""Run the actual standalone executable against isolated fixtures and an optional real export."""
from pathlib import Path
import tempfile,subprocess,sys,shutil,json,zipfile,hashlib,os
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'tests'));sys.path.insert(0,str(base/'src'))
from examples import orbital,banner,tile_demo,pack,addon_demo
from c2_check import project_files,check


def run(exe,paths,save,flags=('--quiet','--zip'),expected=0):
    code=subprocess.run([exe,*flags,'-o',save,*paths],cwd=exe.parent,creationflags=subprocess.CREATE_NO_WINDOW,timeout=300)
    assert code.returncode==expected,(code.returncode,expected)
    results=[(p.parent,json.loads(p.read_text('utf-8'))) for p in save.glob('*/report.json')]
    assert len(results)==len(paths)
    for folder,report in results:
        if report['status']=='failed':
            assert report['errors'] and not list(folder.rglob('*.capx')) and not list(folder.rglob('*.caproj'))
        elif report['status']=='ok':
            assert report['validation']['additional_sids']==[]
            assert report['validation']['moved_events']==[]
            assert report['validation']['disabled_nodes']==0
            with zipfile.ZipFile(folder/report['capx']) as px,zipfile.ZipFile(folder/report['zip']) as z:
                assert z.testzip() is None and px.testzip() is None
                assert len(px.namelist())==report['validation']['project_files']
                assert not any(n.endswith(('.py','.exe','.dll','.cmd','.ps1','SKILL.md')) for n in z.namelist())
                for name in px.namelist():
                    rel=report['project'].split('/')[0]+'/'+name
                    assert px.read(name)==z.read(rel)==(folder/rel).read_bytes(),name
                pack_info=report.get('addon_pack',{})
                if pack_info.get('archive'):
                    assert pack_info['archive'] not in z.namelist()
                    with zipfile.ZipFile(folder/pack_info['archive']) as addons:
                        manifest=json.loads(addons.read('manifest.json'))
                        assert manifest['included']==pack_info['available'] and manifest['missing']==pack_info['missing']
                        assert set(addons.namelist())==set(manifest['sha256'])|{'安装说明.txt','manifest.json'}
                        for entry,digest in manifest['sha256'].items():
                            assert hashlib.sha256(addons.read(entry)).hexdigest()==digest
                            assert entry not in z.namelist() and entry not in px.namelist()
        print(report['title'] if 'title' in report else folder.name,report['status'],report.get('source_events'),report.get('errors',[])[:1],flush=True)
    return results


if __name__=='__main__':
    with tempfile.TemporaryDirectory(prefix='C2 单独验证 ') as td:
        wd=Path(td);exe=wd/'C2Recover.exe';shutil.copyfile(base/'C2Recover.exe',exe)
        game=wd/'素材';game.mkdir();x=orbital(game/'Demo'/'www');y=banner(game/'标语');z=tile_demo(game/'Tile')
        paths=[pack(x,game/'太空 测试.zip'),y/'data.js',z,pack(addon_demo(game/'扩展'),game/'扩展.zip')]
        results=run(exe,paths,wd/'batch',('--smoke-gui','--zip'))
        [(folder,r)]=[(f,r) for f,r in results if r['title']=='Addon Demo']
        assert r['addon_pack']['complete'] and r['addon_pack']['archive']=='Addon Demo-Addons.zip'
        assert r['addon_pack']['available']=={'plugins':['UT_MoblieKeyboard'],'effects':['demo_shader']}
        [(folder,r)]=run(exe,[paths[-1]],wd/'optout',('--zip','--quiet','--no-addon-pack'))
        assert 'archive' not in r['addon_pack'] and not list(folder.rglob('*-Addons.zip'))
        bad=banner(game/'bad');(bad/'objrefs.js').unlink()
        results=run(exe,[bad,x.parent],wd/'batch2',expected=1)
        assert {r['status'] for folder,r in results}=={'failed','ok'}
        for index,arg in enumerate(sys.argv[1:]):
            src=Path(arg).resolve()
            local=wd/('第三方样本'+str(index))/'www';shutil.copytree(src,local)
            before={f:hashlib.sha256(f.read_bytes()).digest() for f in local.rglob('*') if f.is_file()}
            [(path,r)]=run(exe,[local],wd/('full'+str(index)))
            assert all(hashlib.sha256(f.read_bytes()).digest()==h for f,h in before.items())
            assert len(before)==len([f for f in local.rglob('*') if f.is_file()])
            with project_files(path/r['capx']) as (name,read):
                report,_=check(name,read,local/'data.js')
                assert report==r['validation']
            print('real export',len(before),'unchanged source files',report['values_matched'],'values',report['source_event_ids_matched'],'event IDs',report['project_files'],'project files',len(r['guards']),'protected functions')
    print('standalone verification OK')
