import json, sys, glob, os
for p in sorted(glob.glob(os.path.expanduser('~/Library/Logs/DiagnosticReports/Unleashed*.ips'))):
    head, body = open(p).read().split('\n', 1)
    j = json.loads(body)
    print('CRASH', os.path.basename(p), j.get('exception', {}).get('type'), j.get('exception', {}).get('signal'), j.get('termination', {}).get('indicator'))
    print('ASI', json.dumps(j.get('asi'))[:1500])
    imgs = j['usedImages']
    t = j['threads'][j.get('faultingThread', 0)]
    for f in t['frames'][:28]:
        print('  ', imgs[f['imageIndex']].get('name', '?'), f.get('symbol', hex(f.get('imageOffset', 0))))
