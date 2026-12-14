"""Confere se algum efeito ou som sumiu de uma sequencia depois de uma passada do Claude (editor 2, 13/12/2026).

Bug que originou: colocar uma camada de ajuste (ou imagem) com overwriteClip sem in/out no item fez o Premiere colocar
um clipe enorme, que apagou todos os efeitos seguintes da faixa V5 (e da V6 com o vermelho.png). As contagens so foram
olhadas no fim.

Uso: python -I efeitos_sumiram.py <dump_antes.txt> <dump_depois.txt> [--pode-sair 150.85,686.283,...]
Os dumps tem linhas "CLIP|<faixa>|<inicio>|<fim>|<in>|<nome>|dis=0" (dump13 do Claude).
Confere faixas de video V4 em diante e de audio A3 em diante (efeitos, presets e sons).
Sai 1 se algum clipe do "antes" nao existe no "depois" (mesma faixa, mesmo inicio, +-0,02 s), a nao ser os tempos de
--pode-sair (clipes trocados de proposito).
"""
import sys


def ler(p):
    out = []
    for l in open(p, encoding='utf-8'):
        if l.startswith('CLIP|'):
            f = l.rstrip('\n').split('|')
            tr = f[1]
            n = int(tr[1:])
            if (tr[0] == 'V' and n >= 4) or (tr[0] == 'A' and n >= 3):
                out.append((tr, float(f[2]), f[5]))
    return out


def main():
    a = ler(sys.argv[1])
    b = ler(sys.argv[2])
    ok = []
    if '--pode-sair' in sys.argv:
        ok = [float(x) for x in sys.argv[sys.argv.index('--pode-sair') + 1].split(',') if x]
    sumiu = []
    for tr, st, nm in a:
        if any(abs(st - o) < 0.02 for o in ok):
            continue
        if not any(t2 == tr and abs(s2 - st) < 0.02 for t2, s2, _ in b):
            sumiu.append((tr, st, nm))
    if sumiu:
        print('SUMIRAM %d clipes:' % len(sumiu))
        for tr, st, nm in sumiu[:40]:
            print('  %s %d:%05.2f %s' % (tr, st // 60, st % 60, nm))
        sys.exit(1)
    print('OK: nenhum efeito/som sumiu (%d conferidos)' % len(a))


if __name__ == '__main__':
    main()
