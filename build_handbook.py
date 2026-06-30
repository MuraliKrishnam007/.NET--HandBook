#!/usr/bin/env python3
"""
Builds a single combined handbook (Markdown + HTML) from the numbered part files
(00-*.md, 01-*.md, ...) in this folder.

Run it again any time you add a new part (e.g. 03-csharp-advanced.md) and it will
automatically pick it up and rebuild OCM_RECON-Handbook.md / .html.

    python build_handbook.py

No third-party Python packages required.
"""
from __future__ import annotations
import re
import sys
import datetime
from pathlib import Path

# Windows consoles default to cp1252 and choke on arrows/emoji; force UTF-8.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = Path(__file__).resolve().parent
TITLE = "OCM_RECON — Developer Learning Handbook"
SUBTITLE = "Learning C#, .NET & System Design through the CashTrax.Recon codebase"
OUT_MD = HERE / "OCM_RECON-Handbook.md"
OUT_HTML = HERE / "OCM_RECON-Handbook.html"

# ---------------------------------------------------------------------------
# 1. Discover the part files in order (00-, 01-, 02-, ...).
# ---------------------------------------------------------------------------
part_files = sorted(p for p in HERE.glob("[0-9][0-9]-*.md"))
if not part_files:
    sys.exit("No NN-*.md part files found next to this script.")

included_parts = {p.name[:2] for p in part_files}  # e.g. {"00","01","02"}


def slugify(text: str) -> str:
    s = re.sub(r"<[^>]+>", "", text)            # drop any inline html
    s = re.sub(r"[`*_]", "", s)                 # drop md emphasis chars
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def strip_nav(line: str) -> bool:
    """Return True if this is an inter-part navigation line we should drop."""
    t = line.strip()
    return (
        t.startswith("← Back")
        or t.startswith("Next:")
        or t.startswith("Continue to")
        or t.startswith("Continue to **")
    )


def rewrite_links(text: str) -> str:
    """Turn part-file links into internal anchors; neutralise links to parts
    that aren't included yet."""
    def repl(m: re.Match) -> str:
        label, num = m.group(1), m.group(2)
        if num in included_parts:
            return f"[{label}](#part-{num})"
        # part not written yet -> keep the label, drop the dead link
        return label
    # [label](NN-anything.md) or [label](NN-anything.md#frag)
    text = re.sub(r"\[([^\]]+)\]\((\d\d)-[^)]*\.md(?:#[^)]*)?\)", repl, text)
    return text


# ---------------------------------------------------------------------------
# 2. Assemble the combined Markdown.
# ---------------------------------------------------------------------------
today = datetime.date.today().isoformat()
parts: list[dict] = []      # {num, title, h2s:[(id,title)], body}

for pf in part_files:
    num = pf.name[:2]
    raw = pf.read_text(encoding="utf-8").splitlines()

    # find the H1 title
    h1 = next((l for l in raw if l.startswith("# ")), f"# Part {num}")
    title = h1[2:].strip()

    body_lines: list[str] = []
    h2s: list[tuple[str, str]] = []
    in_code = False
    for line in raw:
        if line.lstrip().startswith("```"):
            in_code = not in_code
            body_lines.append(line)
            continue
        if in_code:
            body_lines.append(line)
            continue
        if line.startswith("# "):          # drop original H1 (we re-add an anchored one)
            continue
        if strip_nav(line):
            continue
        if line.startswith("## "):
            sec_title = line[3:].strip()
            sec_id = f"p{num}-{slugify(sec_title)}"
            h2s.append((sec_id, sec_title))
            body_lines.append(f'<a id="{sec_id}"></a>\n\n## {sec_title}')
            continue
        body_lines.append(line)

    body = "\n".join(body_lines)
    body = rewrite_links(body)
    # collapse 3+ blank lines to 2
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    parts.append({"num": num, "title": title, "h2s": h2s, "body": body})

# ---- title page + table of contents -------------------------------------
md: list[str] = []
md.append(f"# {TITLE}\n")
md.append(f"*{SUBTITLE}*\n")
md.append(f"> Generated {today} · {len(parts)} part(s) included.")
md.append(
    "> This handbook is assembled automatically from the part files in "
    "`docs/learning/`. As more parts (03–10) are written, re-run "
    "`build_handbook.py` to refresh it.\n"
)
md.append("---\n")
md.append("## Table of Contents\n")
for p in parts:
    md.append(f"- **[{p['title']}](#part-{p['num']})**")
    for sec_id, sec_title in p["h2s"]:
        md.append(f"  - [{sec_title}](#{sec_id})")
md.append("\n---\n")

# ---- the parts ----------------------------------------------------------
for p in parts:
    md.append(f'<a id="part-{p["num"]}"></a>\n')
    md.append(f"# {p['title']}\n")
    md.append(p["body"])
    md.append("\n\n---\n")

combined_md = "\n".join(md).strip() + "\n"
OUT_MD.write_text(combined_md, encoding="utf-8")
print(f"[ok] wrote {OUT_MD.name}  ({len(combined_md):,} chars, {len(parts)} parts)")

# ---------------------------------------------------------------------------
# 3. Render a self-contained HTML (best-effort: markdown-it if available,
#    otherwise a built-in lightweight converter good enough for these docs).
# ---------------------------------------------------------------------------
CSS = """
:root{--fg:#1f2328;--muted:#656d76;--bg:#fff;--code-bg:#f6f8fa;--border:#d0d7de;--accent:#0969da;}
*{box-sizing:border-box}
body{margin:0;color:var(--fg);background:var(--bg);
 font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;}
.wrap{max-width:880px;margin:0 auto;padding:48px 28px 96px;}
h1,h2,h3,h4{line-height:1.25;font-weight:600;margin:1.6em 0 .6em;}
h1{font-size:2rem;border-bottom:2px solid var(--border);padding-bottom:.3em;}
h2{font-size:1.5rem;border-bottom:1px solid var(--border);padding-bottom:.25em;}
h3{font-size:1.2rem;} h4{font-size:1.05rem;}
a{color:var(--accent);text-decoration:none;} a:hover{text-decoration:underline;}
p,li{color:var(--fg);} ul,ol{padding-left:1.6em;}
code{background:var(--code-bg);padding:.15em .35em;border-radius:6px;
 font:0.88em "SFMono-Regular",Consolas,"Liberation Mono",Menlo,monospace;}
pre{background:var(--code-bg);border:1px solid var(--border);border-radius:8px;
 padding:14px 16px;overflow:auto;} pre code{background:none;padding:0;font-size:0.85em;}
blockquote{margin:1em 0;padding:.4em 1em;color:var(--muted);
 border-left:4px solid var(--border);background:#f6f8fa55;}
table{border-collapse:collapse;width:100%;margin:1em 0;display:block;overflow:auto;}
th,td{border:1px solid var(--border);padding:7px 12px;text-align:left;vertical-align:top;}
th{background:var(--code-bg);} tr:nth-child(even){background:#f6f8fa55;}
hr{border:none;border-top:1px solid var(--border);margin:2.4em 0;}
details{margin:1em 0;padding:.4em 1em;background:var(--code-bg);border:1px solid var(--border);border-radius:8px;}
summary{cursor:pointer;font-weight:600;}
.title-block{text-align:center;margin:2em 0 1em;}
.title-block .sub{color:var(--muted);font-size:1.1rem;}
@media print{.wrap{max-width:none;padding:0 12px;} a{color:var(--fg);} pre,table{page-break-inside:avoid;}}
"""

def try_markdown_it(md_text: str) -> str | None:
    """Render via markdown-it through Node, if it can be obtained."""
    import subprocess, tempfile, json, os
    node = None
    for cand in ("node", "node.exe"):
        try:
            subprocess.run([cand, "--version"], capture_output=True, check=True)
            node = cand
            break
        except Exception:
            continue
    if not node:
        return None
    tmp = Path(tempfile.mkdtemp(prefix="hb_"))
    try:
        # install markdown-it locally (needs network; ignored on failure)
        inst = subprocess.run(
            ["npm", "install", "--no-save", "--silent", "markdown-it@14"],
            cwd=tmp, capture_output=True, text=True, encoding="utf-8",
            errors="replace", shell=(os.name == "nt"),
        )
        if inst.returncode != 0:
            return None
        script = tmp / "render.js"
        script.write_text(
            "const MarkdownIt=require('markdown-it');"
            "const fs=require('fs');"
            "const md=new MarkdownIt({html:true,linkify:true,typographer:true});"
            "process.stdout.write(md.render(fs.readFileSync(process.argv[2],'utf8')));",
            encoding="utf-8",
        )
        src = tmp / "in.md"
        src.write_text(md_text, encoding="utf-8")
        res = subprocess.run(
            [node, str(script), str(src)],
            cwd=tmp, capture_output=True, text=True, encoding="utf-8",
            errors="replace", shell=(os.name == "nt"),
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
        return None
    except Exception:
        return None


def minimal_md_to_html(md_text: str) -> str:
    """A small, dependency-free Markdown->HTML good enough for these handbook
    docs (headings, code fences, tables, blockquotes, lists, inline styles,
    and pass-through of raw <details>/<a> html)."""
    import html as _html

    def inline(s: str) -> str:
        # protect inline code first
        codes: list[str] = []
        def stash(m):
            codes.append(m.group(1)); return f"\x00{len(codes)-1}\x00"
        s = re.sub(r"`([^`]+)`", stash, s)
        # escape everything that isn't an intentional tag (<a>/<details> handled at block level)
        s = re.sub(r"&(?![a-zA-Z#0-9]+;)", "&amp;", s)
        # links [text](url)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        # bold / italic
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
        # restore code
        def restore(m):
            return "<code>" + _html.escape(codes[int(m.group(1))]) + "</code>"
        s = re.sub(r"\x00(\d+)\x00", restore, s)
        return s

    lines = md_text.splitlines()
    out: list[str] = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        # fenced code
        if line.lstrip().startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            out.append("<pre><code>" + _html.escape("\n".join(buf)) + "</code></pre>")
            continue
        # raw html passthrough (anchors, details, summary)
        if re.match(r"\s*</?(details|summary|a|div)\b", line):
            out.append(line); i += 1; continue
        # heading
        m = re.match(r"(#{1,6})\s+(.*)$", line)
        if m:
            lvl = len(m.group(1)); txt = inline(m.group(2))
            out.append(f"<h{lvl}>{txt}</h{lvl}>"); i += 1; continue
        # hr
        if re.match(r"\s*---+\s*$", line):
            out.append("<hr>"); i += 1; continue
        # table (header row then |---| separator)
        if "|" in line and i + 1 < n and re.match(r"\s*\|?[\s:|-]+\|[\s:|-]+$", lines[i+1]):
            def cells(r): return [c.strip() for c in r.strip().strip("|").split("|")]
            head = cells(line); i += 2
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(cells(lines[i])); i += 1
            t = ["<table><thead><tr>"] + [f"<th>{inline(c)}</th>" for c in head] + ["</tr></thead><tbody>"]
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t)); continue
        # blockquote
        if line.lstrip().startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i])); i += 1
            out.append("<blockquote>" + inline("<br>".join(buf)) + "</blockquote>")
            continue
        # lists
        if re.match(r"\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"\s*\d+\.\s+", line))
            tag = "ol" if ordered else "ul"
            buf = []
            while i < n and re.match(r"\s*([-*]|\d+\.)\s+", lines[i]):
                item = re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])
                buf.append(f"<li>{inline(item)}</li>"); i += 1
            out.append(f"<{tag}>" + "".join(buf) + f"</{tag}>")
            continue
        # blank
        if not line.strip():
            i += 1; continue
        # paragraph
        buf = [line]; i += 1
        while i < n and lines[i].strip() and not re.match(
            r"\s*(#{1,6}\s|```|>|\||[-*]\s|\d+\.\s|---+\s*$|</?(details|summary|a|div)\b)", lines[i]):
            buf.append(lines[i]); i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


body_html = try_markdown_it(combined_md)
engine = "markdown-it"
if not body_html:
    body_html = minimal_md_to_html(combined_md)
    engine = "built-in converter (no network for markdown-it)"

html_doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<style>{CSS}</style>
</head><body><div class="wrap">
{body_html}
</div></body></html>
"""
OUT_HTML.write_text(html_doc, encoding="utf-8")
print(f"[ok] wrote {OUT_HTML.name}  (rendered with {engine})")
print("\nTo get a PDF: open the .html in a browser -> Print -> Save as PDF.")