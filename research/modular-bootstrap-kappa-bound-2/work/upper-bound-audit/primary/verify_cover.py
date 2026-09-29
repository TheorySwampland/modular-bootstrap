"""Independent rational geometry check of the saved primary interval cover."""

from collections import Counter
from fractions import Fraction as Q
import gzip
import hashlib
import json
from pathlib import Path

from flint import arb, ctx

ctx.prec = 192
root = (Q(1, 10000), Q(1, 128), Q(0), Q(1))
directory = Path(__file__).parent
data_path = directory / 'certificate.rectangle.jsonl'
if data_path.exists():
    stream = data_path.open()
else:
    stream = gzip.open(directory / 'certificate.rectangle.jsonl.gz', 'rt')
paths = []
count = Counter()
digest = hashlib.sha256()
maximum = arb(-1)
for line in stream:
    digest.update(line.encode())
    record = json.loads(line)
    target = tuple(map(Q, record[:4]))
    upper = arb(record[4])
    assert upper < arb(19) / 10
    maximum = maximum.max(upper)
    current, code = root, ''
    while current != target:
        ra, rb, va, vb = current
        ta, tb, tc, td = target
        assert ra <= ta < tb <= rb and va <= tc < td <= vb
        if 128 * (rb - ra) > vb - va:
            mid = (ra + rb) / 2
            if tb <= mid:
                current, bit = (ra, mid, va, vb), '0'
            else:
                assert ta >= mid
                current, bit = (mid, rb, va, vb), '1'
        else:
            mid = (va + vb) / 2
            if td <= mid:
                current, bit = (ra, rb, va, mid), '0'
            else:
                assert tc >= mid
                current, bit = (ra, rb, mid, vb), '1'
        code += bit
        assert len(code) < 200
    paths.append(code)
    count[len(code)] += 1
stream.close()
paths.sort()
assert all(not b.startswith(a) for a, b in zip(paths, paths[1:]))
kraft = sum((Q(n, 2 ** depth) for depth, n in count.items()), Q(0))
assert kraft == 1
summary = json.loads((directory / 'certificate.json').read_text())
assert summary['complete'] and summary['pending'] == 0
assert summary['passed'] == len(paths)
assert summary['rectangle_sha256'] == digest.hexdigest()
result = {'complete_partition': True, 'recorded_upper_bounds_below_1_9': True,
          'count': len(paths), 'depth_count': dict(sorted(count.items())),
          'kraft_sum': str(kraft), 'maximum_recorded_upper': str(maximum),
          'rectangle_sha256': digest.hexdigest()}
(directory / 'cover-verification.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
