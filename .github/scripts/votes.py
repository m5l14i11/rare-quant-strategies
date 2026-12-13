"""Reads the thumbs up of every open issue with the label "vote" and writes them on the front page."""
import html
import json
import re
import subprocess

START, END = "<!-- votes:start -->", "<!-- votes:end -->"


PAGE_W = 1000


def h(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(options):
    w = PAGE_W // len(options)
    widths = [w] * (len(options) - 1) + [PAGE_W - w * (len(options) - 1)]
    head = "".join(f'<th align="left" width="{x}"><a href="{html.escape(o["url"], quote=True)}">{h(o["option"])}</a></th>'
                   for o, x in zip(options, widths))
    row = "".join(f"<td>{o['votes']} vote{'' if str(o['votes']) == '1' else 's'}</td>" for o in options)
    return ["<table>", "<tr>" + head + "</tr>", "<tr>" + row + "</tr>", "</table>"]


def main():
    repo = subprocess.run(["gh", "repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner"],
                          capture_output=True, text=True, check=True).stdout.strip()
    out = subprocess.run(["gh", "api", f"repos/{repo}/issues?labels=vote&state=open&per_page=50&sort=created&direction=asc"],
                         capture_output=True, text=True, check=True).stdout
    options = [{"option": re.sub(r"^Vote:\s*", "", " ".join(i["title"].split())), "url": i["html_url"], "votes": i["reactions"]["+1"]}
               for i in json.loads(out) if "pull_request" not in i]
    page = open("README.md", encoding="utf-8").read()
    if not options or START not in page or END not in page:
        return
    head, rest = page.split(START, 1)
    tail = rest.split(END, 1)[1]
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(head + START + "\n" + "\n".join(table(options)) + "\n" + END + tail)


if __name__ == "__main__":
    main()
