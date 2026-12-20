import csv, glob, os, re
rows = []
for f in glob.glob('results/*.jtl'):
    name, kind, users = os.path.basename(f)[:-4].split('_')
    d = list(csv.DictReader(open(f)))
    if not d: continue
    t = sorted(int(r['elapsed']) for r in d)
    start = min(int(r['timeStamp']) for r in d)
    end = max(int(r['timeStamp']) + int(r['elapsed']) for r in d)
    cpu, mem = [], []
    for line in open(f[:-4] + '.stats'):
        c, m = line.strip().split(';')
        cpu.append(float(c.rstrip('%')))
        v, unit = re.match(r'([\d.]+)(\w+)', m).groups()
        mem.append(float(v) * {'KiB': 1/1024, 'MiB': 1, 'GiB': 1024}.get(unit, 1))
    avg = lambda x: sum(x) / len(x) if x else 0
    rows.append((kind, int(users), name, avg(t), t[int(.95 * (len(t) - 1))],
                 len(d) * 1000 / (end - start), 100 * sum(r['success'] != 'true' for r in d) / len(d),
                 avg(cpu), max(mem, default=0)))
with open('results/results.md', 'w') as o:
    o.write('| Type | Users | Framework | Avg (ms) | P95 (ms) | Req/s | Erreurs % | CPU moy % | RAM max MiB |\n' + '|---' * 9 + '|\n')
    for r in sorted(rows):
        o.write('| %s | %d | %s | %.0f | %d | %.0f | %.2f | %.0f | %.0f |\n' % r)
print('OK -> results/results.md')
