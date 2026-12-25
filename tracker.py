import re, subprocess
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

log = subprocess.check_output(
    ["git", "log", "--format=%an|%ad", "--date=short-local"], text=True)
dates = [d for a, d in (line.rsplit("|", 1) for line in log.splitlines())
         if a != "github-actions[bot]"]
days = sorted({datetime.strptime(d, "%Y-%m-%d").date() for d in dates})
today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

longest = run = 0
prev = None
for d in days:
    run = run + 1 if prev and (d - prev).days == 1 else 1
    longest, prev = max(longest, run), d

current = 0
d = today if today in days else today - timedelta(days=1)
while d in days:
    current, d = current + 1, d - timedelta(days=1)

months = len({(d.year, d.month) for d in days})
this_month = sum((d.year, d.month) == (today.year, today.month) for d in days)

table = f"""<!--TRACKER:START-->
| 🔥 Current streak | 🏆 Longest streak | 📅 Commit days | 🗓 Active months | 📆 Days this month | 💻 Commits |
|:-:|:-:|:-:|:-:|:-:|:-:|
| {current} | {longest} | {len(days)} | {months} | {this_month} | {len(dates)} |
<!--TRACKER:END-->"""

with open("README.md", encoding="utf-8") as f:
    text = f.read()
text = re.sub(r"<!--TRACKER:START-->.*?<!--TRACKER:END-->", table, text, flags=re.S)
with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)
