"""Extract only rustc, cargo and the MSVC standard library from Rust standalone tar."""
import pathlib
import shutil
import tarfile

root = pathlib.Path.cwd()
with tarfile.open(root / 'downloads/rust.tar.xz', 'r:xz') as archive:
    archive.extractall(root / 'downloads/rust-extracted', filter='data')
bundle = next((root / 'downloads/rust-extracted').iterdir())
target = root / 'tools/rust'
target.mkdir(parents=True, exist_ok=True)
for component in ('rustc', 'rust-std-x86_64-pc-windows-msvc', 'cargo'):
    folder = bundle / component
    for entry in folder.iterdir():
        if entry.name == 'manifest.in':
            continue
        destination = target / entry.name
        if entry.is_dir():
            shutil.copytree(entry, destination, dirs_exist_ok=True)
        else:
            shutil.copy2(entry, destination)
for entry in bundle.iterdir():
    if entry.is_file():
        shutil.copy2(entry, target / entry.name)
for required in ('bin/rustc.exe', 'bin/cargo.exe', 'lib/rustlib/x86_64-pc-windows-msvc/lib'):
    if not (target / required).exists():
        raise SystemExit(f'missing Rust component: {required}')
print('Rust lite extracted')
