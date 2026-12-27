"""Extract a saved Horrd Cookware v1.0.0 selection with Python 3.9+."""
import argparse
import hashlib
import json
import re
import shutil
import sys
from contextlib import ExitStack
from pathlib import Path
from zipfile import BadZipFile, ZipFile

HASHES = {
    'realtime': 'f268b2bd2fd377909fcb4d8c48d4684ce9ee3246ab178fbc153e93566c691922',
    'detail': '4a8fc141e5b544f5abb11acbd4f715b59cbfb2927d508ac9d3ede8fd5d275e60',
}


def read_plan(path):
    if path.stat().st_size > 16384:
        raise ValueError('Expected a small cookware plan.')
    plan = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(plan, dict) or plan.get('pack') != 'horrd-cookware-v1.0.0':
        raise ValueError('Use a v1.0.0 cookware plan.')
    files = plan.get('files')
    if not isinstance(files, list) or not 1 <= len(files) <= 20:
        raise ValueError('Choose between 1 and 20 models.')
    result = {}
    for row in files:
        if not isinstance(row, dict) or row.get('edition') not in tuple(HASHES):
            raise ValueError('Unknown edition.')
        name = row.get('file')
        if not isinstance(name, str) or not re.fullmatch(r'models/[a-z0-9-]+\.glb', name) or name in result:
            raise ValueError('Invalid or repeated filename.')
        result[name] = row['edition']
    return result


def extract(plan, archives, output):
    selection = read_plan(plan)
    with ExitStack() as stack:
        sources = {}
        for edition in sorted(set(selection.values())):
            path = archives / f'horrd-cookware-{edition}.zip'
            src = stack.enter_context(path.open('rb'))
            digest = hashlib.sha256()
            for chunk in iter(lambda: src.read(1024 * 1024), b''):
                digest.update(chunk)
            if digest.hexdigest() != HASHES[edition]:
                raise ValueError(f'Checksum mismatch for {path}. Download the original v1.0.0 ZIP.')
            sources[edition] = stack.enter_context(ZipFile(src))
        for name, edition in selection.items():
            if name not in sources[edition].namelist():
                raise ValueError(f'Unknown cookware model {name}.')
        output.mkdir()
        try:
            for name, edition in selection.items():
                with sources[edition].open(name) as src, (output / Path(name).name).open('xb') as dest:
                    shutil.copyfileobj(src, dest)
            (output / 'LICENSE.txt').write_bytes(sources[edition].read('LICENSE.txt'))
            (output / 'selection.json').write_text(json.dumps(selection, indent=2), encoding='utf-8')
        except Exception:
            shutil.rmtree(output, ignore_errors=True)
            raise
    return len(selection)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('archives', type=Path, help='Directory containing the original ZIPs')
    parser.add_argument('output', type=Path, help='New directory for the selected GLBs')
    args = parser.parse_args()
    try:
        count = extract(args.plan, args.archives, args.output)
    except (OSError, ValueError, BadZipFile) as exc:
        sys.exit(str(exc))
    print(f'Extracted {count} models into {args.output}')
