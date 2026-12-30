import re, subprocess, sys, os
binary, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
data = open(binary, 'rb').read()
blobs = [data]
pos = 0
while (i := data.find(b'\x28\xb5\x2f\xfd', pos)) >= 0:
    pos = i + 4
    raw = subprocess.run(['zstd', '-d', '-c'], input=data[i:i + 40_000_000], capture_output=True).stdout
    if len(raw) > 20_000_000 and b'MTLB' in raw:
        blobs.append(raw)
n = 0
for k, b in enumerate(blobs):
    c = 0
    for m in re.finditer(b'MTLB', b):
        size = int.from_bytes(b[m.start() + 16:m.start() + 24], 'little')
        if 64 < size < 4_000_000 and m.start() + size <= len(b):
            open(f'{out}/{k}_{c:04}.metallib', 'wb').write(b[m.start():m.start() + size]); c += 1
    print('blob', k, 'metallibs', c)
