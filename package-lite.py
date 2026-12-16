import hashlib, json, pathlib, zipfile
root = pathlib.Path('lite-kit')
out = pathlib.Path('artifacts'); out.mkdir(exist_ok=True)
version = json.loads((root/'package.json').read_text(encoding='utf-8'))['version']
archive = out / f'ConfigReviewer-{version}-windows-x64-dev-env-lite.zip'
hashes = []
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6, strict_timestamps=False) as z:
    for p in sorted(root.rglob('*')):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        data = p.read_bytes()
        hashes.append(f'{hashlib.sha256(data).hexdigest()}  {rel}')
        z.writestr(rel, data)
    z.writestr('SHA256SUMS.txt', '\n'.join(hashes) + '\n')
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(out / f'{archive.name}.sha256.txt').write_text(f'{digest}  {archive.name}\n', encoding='utf-8')
print(json.dumps({'path': str(archive), 'bytes': archive.stat().st_size, 'files': len(hashes), 'sha256': digest}, ensure_ascii=False))
