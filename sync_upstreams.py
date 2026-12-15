"""Opt-in clone of selected upstreams; no third-party installers run."""
import argparse, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent

def main():
    p = argparse.ArgumentParser()
    p.add_argument('names', nargs='*')
    p.add_argument('--all', action='store_true')
    a = p.parse_args()
    rows = [s.split('\t') for s in (ROOT/'upstreams.tsv').read_text().splitlines() if s and not s.startswith('#')]
    if not a.all and not a.names:
        print('\n'.join(f'{n}: {role} [{status}]' for n, _, role, status in rows)); return
    known = {r[0] for r in rows}
    if set(a.names)-known: p.error('Unknown names: '+str(set(a.names)-known))
    (ROOT/'upstreams').mkdir(exist_ok=True)
    failed = []
    for name, url, _, _ in rows:
        if not a.all and name not in a.names: continue
        dest = ROOT/'upstreams'/name
        if dest.exists(): print(f'Skip existing {name}'); continue
        if subprocess.run(['git','clone','--depth','1','--',url,str(dest)]).returncode: failed.append(name)
    if failed: raise SystemExit('Failed clones: '+', '.join(failed))
if __name__ == '__main__': main()
