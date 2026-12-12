"""Measure the V4 edition. Requires Poppler utilities and the full V4 checkout."""
from pathlib import Path
import csv, re, subprocess, json
from collections import Counter

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
pages=subprocess.check_output(['pdftotext','-layout',ROOT/'v4-review/Paperback.pdf','-'],text=True).split('\f')[:-1]
starts={int(m[1]):i for i,p in enumerate(pages,1) if (m:=re.search(r'^CHAPTER (\d+)\s*$',p,re.M))}
print(starts)
def save(name,rows):
    with (HERE/name).open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def words(s):
    s=re.sub(r'<!--.*?-->|!\[.*?\]\(.*?\)\{.*?\}|\{#.*?\}|\[@.*?\]|\^\[.*?\]','',s,flags=re.S)
    return len(re.findall(r"\b[\w’'-]+\b",s))
rows=[]
figs=[]
titles=Counter()
for i in range(1,22):
    root,=(ROOT/'draft').glob(f'part-*/ch{i:02}-*')
    chunks=[]
    for path in sorted(root.glob('*.md')):
        text=path.read_text()
        for part in re.split(r'(?m)(?=^## )',text):
            if not part.strip(): continue
            heading=part.splitlines()[0].split(' {#')[0][3:] if part.startswith('## ') else 'Opening'
            titles[heading]+=1
            family='body'
            if heading in ['Open Problems','Where the Human Stays','Half-Life','Conclusion','Additional Resources']: family='ending'
            elif 'Undercurrents' in heading or heading.startswith('Whom You'): family='recurring'
            chunks.append(dict(ch=i,pdf=starts[i],section=heading,words=words(part),family=family,subheads=len(re.findall('^### ',part,re.M)),source=str(path.relative_to(ROOT))))
        for m in re.finditer(r'^!\[Figure ([\d-]+)\. (.*?)\]\((.*?)\)\{.*?alt="(.*?)"\}',text,re.M):
            key,caption,src,alt=m.groups()
            pdf=Path(src).with_suffix('.pdf').name
            hits=[n for n,p in enumerate(pages,1) if re.search(r'^\s*Figure '+key+r'\.',p,re.M)]
            action='retain for print review'
            if 'lifecycle' in pdf and i>=6: action='merge into running head'
            if key in ['1-2','2-4','6-7','8-7','10-4','12-4','12-6','17-5','17-6','20-6','21-4']: action='keep decision, check labels'
            if key in ['16-4','16-5']: action='move to appendix or replace'
            if key in '1-3 1-4 1-5 3-3 4-3 5-1 5-3 6-3 7-2 8-3 10-4 13-5 16-2 17-3 19-4 20-2 21-3'.split(): action='typeset as text or table'
            if key in '1-1 4-1 5-4 8-6 13-6 14-3 15-5 18-3 18-4 20-1'.split(): action='relocate to field guide or web'
            if key in '1-2 6-6 6-7 8-7 10-2 11-5 12-4 13-7 16-3 17-4 18-6 20-6 21-4'.split(): action='redraw around one decision'
            figs.append(dict(figure=key,pdf_page='/'.join(map(str,hits)),asset=pdf,caption_words=words(caption),alt_words=words(alt),action=action,caption=re.sub('<!--.*?-->','',caption).strip(),alt=alt))
    rows+=chunks
    print(i,starts[i],sum(r['words'] for r in chunks),sum(r['words'] for r in chunks if r['family']!='body'),sum(r['subheads'] for r in chunks))
save('sections.csv',rows)
save('figures.csv',figs)
print(len(pages),len(rows),len(figs),titles.most_common(8))
print({f:sum(r['words'] for r in rows if r['family']==f) for f in ['body','ending','recurring']})
print([(r['figure'],r['pdf_page']) for r in figs if not r['pdf_page'].isdigit()])
