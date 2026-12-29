cd "$(dirname "$0")"; while pgrep -f "queda.py" >/dev/null; do sleep 5; done
export TH=2
r(){ [ -f "$1" ] || "${@:2}" >> resto.log 2>&1; }
(r fg1.png python3 fogo.py 1 fg1.png; r sfd.png python3 salao.py sfd.png 1440 900 fg; for i in 0 ; do python3 camadas3.py 0 36 2 >>resto.log 2>&1; done) &
(r fg2.png python3 fogo.py .5 fg2.png; r sbd.png python3 salao.py sbd.png 1440 900 bg; python3 cardapio.py combo casal simples salada bacon cebola tudo duplo tudao especial fritas copo >>resto.log 2>&1; python3 camadas3.py 1 36 2 >>resto.log 2>&1) &
wait; echo FIM
