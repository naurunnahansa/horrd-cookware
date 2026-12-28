"""Check whether a GLB byte budget leaves room for its existing images."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import struct


def images(blob):
    """Return size and fingerprint per distinct embedded range in a standard GLB."""
    magic, version, total, n, kind = struct.unpack_from('<4sIII4s', blob)
    if (magic, version, total, kind) != (b'glTF', 2, len(blob), b'JSON') or n % 4:
        raise ValueError('Expected a binary glTF 2.0 file')
    data = json.loads(blob[20:20+n].decode('utf-8'))
    if not data.get('images'):
        return Counter()
    length, tag = struct.unpack_from('<I4s', blob, 20+n)
    start = 28+n
    buf = data['buffers'][0]
    if tag != b'BIN\0' or 'uri' in buf or start+length > total or length < buf['byteLength']:
        raise ValueError('Expected an embedded binary buffer')
    ranges = set()
    for image in data['images']:
        index = image.get('bufferView')
        if 'uri' in image or type(index) is not int or index < 0:
            raise ValueError('Only embedded buffer-view images are supported')
        view = data['bufferViews'][index]
        a, size = view.get('byteOffset', 0), view['byteLength']
        if view['buffer'] != 0 or view.get('extensions') or a < 0 or size <= 0 or a+size > buf['byteLength']:
            raise ValueError('Invalid or unsupported image range')
        ranges.add((a, a+size))
    last = 0
    result = Counter()
    for a, b in sorted(ranges):
        if a < last:
            raise ValueError('Partially overlapping images are unsupported')
        last = b
        result[b-a, sha256(memoryview(blob)[start+a:start+b]).digest()] += 1
    return result


def measure(blob, budget):
    parts = images(blob)
    size = sum(n * count for (n, _), count in parts.items())
    return parts, size, budget-size, budget-len(blob)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('budget', type=int, help='Maximum GLB size in bytes')
    parser.add_argument('files', type=Path, nargs='+')
    args = parser.parse_args()
    if args.budget <= 0:
        parser.error('The byte limit must be positive')
    first = None
    for path in args.files:
        try:
            parts, size, room, spare = measure(path.read_bytes(), args.budget)
        except (OSError, KeyError, IndexError, TypeError, ValueError, struct.error) as error:
            parser.error(f'{path} — {error}')
        print(path)
        print(f'  Image bytes {size:,} | Other bytes {room-spare:,}')
        if first is None:
            first = parts
        elif first or parts:
            print('  Same embedded image payloads as first file' if first == parts
                  else '  Different embedded image payloads from first file')
        if spare >= 0:
            print(f'  Fits with {spare:,} bytes to spare')
        elif room <= 0:
            print('  Images alone leave no room for the rest of the GLB')
        else:
            print(f'  Keeping the images leaves {room:,} bytes for everything else')
            print(f'  Still need to cut {abs(spare):,} bytes')
