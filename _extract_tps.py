import re
html = open("jetpack.html", encoding="utf-8").read()
parts = re.split(r'<section class="part" id="(tp\d+)">', html)
for i in range(1, len(parts), 2):
    tid = parts[i]
    body = parts[i + 1]
    h4 = re.findall(r'<h4><span class="cn">\d+</span>(.*?)</h4>', body)
    steps = re.findall(r'<div class="extitle"><h3>(.*?)</h3>', body)
    print("===", tid)
    print(" CONCEPTS:", " | ".join(h4))
    print(" STEPS:", " | ".join(steps))
