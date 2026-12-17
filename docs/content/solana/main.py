import os
import pathlib

src = '/home/ubuntu/src/pxsol/doc/zh/markdown/content'
dst = pathlib.Path(__file__).parent

for e in os.scandir(src):
    new = pathlib.Path(e.path).read_text()
    new = new.replace('![img](../img/', '![img](../../img/solana/')
    old = dst.joinpath(e.name).read_text()
    if old == new:
        continue
    print(f'update {e.name}')
    dst.joinpath(e.name).write_text(new)
