set -e
mkdir -p ../build/v4work
pandoc -f markdown-smart -t html5 Audit.md -o ../build/v4work/report-body.html
sed -i "/<colgroup>/,/<\/colgroup>/d" ../build/v4work/report-body.html
{ echo '<!doctype html><html lang="en"><meta charset="utf-8"><title>The Last Commit • Developmental audit</title><link rel="stylesheet" href="layout.css"><body>'; cat ../build/v4work/report-body.html; echo '</body></html>'; } >Review.html
weasyprint Review.html The-Last-Commit-Audit.pdf
pdftotext -layout The-Last-Commit-Audit.pdf ../build/v4work/report-extract
python3 - <<'PY'
for i,page in enumerate(open('../build/v4work/report-extract').read().split('\f')[:-1],1):
 lines=[x.strip() for x in page.splitlines() if x.strip() and not x.startswith(('THE LAST','AUTHOR REVIEW'))]
 print(i,len(lines),lines[0][:48],lines[-1][-24:])
PY
