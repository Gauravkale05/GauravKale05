import json, os, urllib.request

def fetch():
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount}}}}}}'
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": "Gauravkale05"}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    data = json.load(urllib.request.urlopen(req))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [[d["contributionCount"] for d in w["contributionDays"]] for w in weeks][-26:]

def draw(weeks):
    days = [n for w in weeks for n in w]
    top = max(days + [1])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" font-family="monospace" font-size="13" fill="#768390">',
           '<style>.t{animation:r .9s ease-out both}@keyframes r{from{opacity:0;transform:translateY(20px)}}</style>',
           f'<text x="10" y="20">{sum(days)} contributions, {sum(n > 0 for n in days)} active days, last {len(weeks)} weeks</text>']
    cells = sorted(((w + d, w, d, n) for w, col in enumerate(weeks) for d, n in enumerate(col)))
    for depth, w, d, n in cells:
        x, y = 160 + (w - d) * 20, 130 + (w + d) * 8
        h = 3 + round(80 * (n / top) ** 0.6) if n else 3
        c = ("#fca311", "#c77f0a", "#e09110") if n else ("#8b949e55", "#8b949e33", "#8b949e44")
        faces = [(f"M{x} {y-h}l18 7-18 7-18-7z", c[0]),
                 (f"M{x-18} {y+7-h}l18 7v{h}l-18-7z", c[1]),
                 (f"M{x} {y+14-h}l18-7v{h}l-18 7z", c[2])]
        out.append(f'<g class="t" style="animation-delay:{depth*0.05:.2f}s">' + "".join(f'<path d="{p}" fill="{f}"/>' for p, f in faces) + "</g>")
    return "\n".join(out) + "</svg>"

if __name__ == "__main__":
    open("activity.svg", "w").write(draw(fetch()))
