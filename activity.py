import json, os, urllib.request

def fetch():
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount}}}}}}'
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": "Gauravkale05"}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    data = json.load(urllib.request.urlopen(req))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks][-26:]

def draw(totals):
    top = max(totals + [1])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 170" font-family="monospace" font-size="13" fill="#768390">',
           f'<text x="10" y="18">{sum(totals)} contributions in the last {len(totals)} weeks</text>']
    for i, n in enumerate(totals):
        h = max(2, round(110 * n / top))
        out.append(f'<rect x="{10 + i * 30}" y="{150 - h}" width="22" height="{h}" fill="#2f9e78"/>')
    out.append('<text x="10" y="167">each bar is one week</text></svg>')
    return "\n".join(out)

if __name__ == "__main__":
    open("activity.svg", "w").write(draw(fetch()))
