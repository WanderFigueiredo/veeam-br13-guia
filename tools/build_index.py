import markdown, re, glob, os, html, sys
repo = sys.argv[1]
files = sorted(glob.glob(os.path.join(repo, 'docs', '*.md')))
nav, secs = [], []
for f in files:
    txt = open(f, encoding='utf-8').read()
    txt = txt.split('\n---\n')[0]  # remove rodapé de navegação
    sid = os.path.basename(f)[:-3]
    title = txt.splitlines()[0].lstrip('# ').strip()
    body = markdown.markdown(txt, extensions=['fenced_code', 'tables'])
    subs = re.findall(r'^## (.+)$', txt, re.M)
    # ids nos h2
    def addid(m, c=[0]):
        c[0] += 1
        return f'<h2 id="{sid}-{c[0]}">'
    body = re.sub(r'<h2>', addid, body)
    body = re.sub(r'<h1>', f'<h1 id="{sid}">', body, count=1)
    secs.append(f'<section class="cap" data-id="{sid}">{body}</section>')
    sub = ''.join(f'<li><a href="#{sid}-{i+1}">{html.escape(s)}</a></li>' for i, s in enumerate(subs))
    nav.append(f'<li><a class="n1" href="#{sid}">{html.escape(title)}</a>' + (f'<ul>{sub}</ul>' if sub else '') + '</li>')

page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html'), encoding='utf-8').read()
page = page.replace('{{NAV}}', ''.join(nav)).replace('{{CONTENT}}', '\n'.join(secs))
open(os.path.join(repo, 'index.html'), 'w', encoding='utf-8').write(page)
print(len(files), 'capítulos')
