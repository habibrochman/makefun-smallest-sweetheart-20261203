import json, os, re

M = 'happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
W = lambda s: re.findall(r'[^\W_]+', s)
N = lambda s: [w for w in W(s) if w != 'I' and w[0].isupper()]

f = os.listdir('/input')[0]
c = json.load(open('/input/' + f))
n, m, h, g = c['name'], c['mood'], c['history'], c['message']
u = [x[6:] for x in h if x[:6] == 'user: ']
p = [x[11:] for x in h if x[:11] == 'companion: ']

d = {w.lower() for w in W(g) if len(w) > 2}
r = []
for l in u:
    if any(len(w) > 2 and w.lower() in d for w in W(l)):
        for x in N(l):
            if x not in r: r += [x]

s = f"Oh {n}, {M[M.index(m) + 1]}! " + (f"I remember {', '.join(r)}." if r else "I am here for you.") + " I am all ears, tell me more."
if p and [w.lower() for w in W(s)] == [w.lower() for w in W(p[-1])]:
    s += ' Again.'

t = []
for x in N(g):
    if x not in t: t += [x]
b = []
for x in t:
    if b and len(b[-1]) + 1 + len(x) < 96:
        b[-1] += ' ' + x
    else:
        b += [x]

open('/output/' + f[:-3] + '.out', 'w').write(json.dumps({'reply': s, 'remember': b}) + '\n')
