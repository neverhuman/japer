import csv,subprocess
from pathlib import Path
import concurrent.futures
from html import escape
here=Path(__file__).resolve().parent
cache=here.parent/'build/v4work/atlas'
cache.mkdir(exist_ok=True)
figs=sorted(csv.DictReader((here/'figures.csv').open()),key=lambda r: int(r['pdf_page']))
def art(row):
    pdf=here.parent/'build/v4-kdp/figures'/row['asset']
    out=cache/row['figure']
    subprocess.run(['pdftoppm','-singlefile','-scale-to','740','-png',pdf,out],check=True)
    return f'<div><b>{row["figure"]}</b> · PDF {row["pdf_page"]}<img src="{out.name}.png" alt="{escape(row["alt"],quote=True)}"></div>'
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    html=''.join(pool.map(art,figs))
(cache/'atlas.html').write_text("""<meta charset="utf-8"><style>@page{size:12in 12in;margin:.36in;@bottom-right{content:counter(page);font:10pt sans-serif}}body{margin:0;font:10pt sans-serif}div{width:32.9%;height:2.70in;display:inline-block;vertical-align:top;break-inside:avoid}img{display:block;object-fit:contain;width:96%;height:2.43in}</style>"""+html)
subprocess.run(['weasyprint',cache/'atlas.html',here/'atlas.pdf'],check=True)
subprocess.run(['pdftoppm','-scale-to','790','-png',here/'atlas.pdf',cache/'pg'],check=True)
