#!/usr/bin/env python3
"""Check hashes of the bound round-10 package; not a mathematical proof check."""
import hashlib
import json
from pathlib import Path

def main():
    root=Path(__file__).resolve().parent
    manifest=json.loads((root/'manifest.json').read_text())
    errors=[]
    for name, digest in manifest['sha256'].items():
        path=root/name
        if not path.is_file(): errors.append(name+': missing')
        elif hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            errors.append(name+': hash mismatch')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f"Verified {len(manifest['sha256'])} file hashes. This is preservation, not proof verification.")

if __name__=='__main__':main()
