cd "$(dirname "$0")"; export TH=2
(python3 cardapio.py combo casal bfritas simples salada bacon >r1.log 2>&1; python3 camadas3.py 1 36 2 >>r1.log 2>&1)&
(python3 cardapio.py copo cebola tudo duplo tudao especial >r2.log 2>&1; python3 camadas3.py 0 36 2 >>r2.log 2>&1)& wait; echo FIM
