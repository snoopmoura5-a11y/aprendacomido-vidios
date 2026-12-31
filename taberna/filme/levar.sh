#!/bin/bash
# leva o site para o repositório do link direto (taberna-carioca) — uso: bash levar.sh /home/user/taberna-carioca
set -e
O=$(cd "$(dirname "$0")/.." && pwd); D=$1; U=https://snoopmoura5-a11y.github.io/taberna-carioca/
cp -r "$O"/{site.js,dados.js,b,gira,i,peca,v} "$D"/; touch "$D/.nojekyll"
python3 - "$O/index.html" "$D/index.html" "$U" <<'P'
import sys, re
s = open(sys.argv[1]).read(); u = sys.argv[3]
s = re.sub(r'<meta name="claude:search"[^>]*>\n', '', s)
d = 'Hambúrguer na brasa com entrega em casa. Veja o cardápio, monte do seu jeito e peça pelo WhatsApp.'
og = f'''<link rel="canonical" href="{u}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:url" content="{u}">
<meta property="og:title" content="Taberna Carioca"><meta property="og:description" content="{d}">
<meta property="og:image" content="{u}i/link.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
'''
assert s.count('<link rel="icon"') == 1
open(sys.argv[2], 'w').write(s.replace('<link rel="icon"', og+'<link rel="icon"'))
P
