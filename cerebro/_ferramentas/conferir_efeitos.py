"""Confere 3 erros de efeito que o editor 2 corrigiu no 12-12 Tevis (13/12/2026).

1. IMPACTO (camada de ajuste com Transform crescendo ate 162,5): o ultimo keyframe de opacidade tem que ser 0.
   Sem isso o efeito acaba seco (4:41, 6:11, 12:39).
2. SHAKE com Camera Shake numa camada de ajuste: nao pode esticar (Transform com Uniform Scale desligado e escala
   diferente de 100) e nao pode mostrar borda preta (Motion Scale da camada >= 110) (4:48, 5:17, 14:03).
3. FLASH de transicao: uma cor solida so (duas Color Matte coladas na mesma faixa = erro, 8:08).

Uso: python -I conferir_efeitos.py <dump.txt>   (dump13 do Claude: linhas CLIP| + propriedades)
Sai 1 se achar erro.
"""
import sys


def ler(p):
    clips = []
    cur = None
    for l in open(p, encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('CLIP|'):
            f = l.split('|')
            cur = {'tr': f[1], 'st': float(f[2]), 'en': float(f[3]), 'nome': f[5], 'p': {}}
            clips.append(cur)
        elif cur is not None and '=' in l:
            k, _, v = l.strip().partition('=')
            cur['p'][k] = v
    return clips


def keys(v):
    if not v.startswith('K:'):
        return None
    out = []
    for kv in v[2:].split():
        t, _, x = kv.partition('=')
        try:
            out.append((float(t), float(x)))
        except ValueError:
            pass
    return out


def tc(s):
    return '%d:%05.2f' % (s // 60, s % 60)


def main():
    cl = ler(sys.argv[1])
    erros = []
    for c in cl:
        if c['nome'] != 'Adjustment Layer':
            continue
        p = c['p']
        esc = None
        for k, v in p.items():
            if k.startswith('Transform/AE.ADBE Geometry/3/'):
                esc = v
        op = p.get('Opacity/AE.ADBE Opacity/0/Opacity', '')
        ke = keys(esc) if esc else None
        if ke and abs(ke[-1][1] - 162.5) < 0.6:
            ko = keys(op)
            if not ko or ko[-1][1] > 0.5:
                erros.append('IMPACTO %s %s: opacidade nao termina em 0 (%s)' % (c['tr'], tc(c['st']), op))
        if any(k.startswith('Camera Shake/') for k in p):
            uni = p.get('Transform/AE.ADBE Geometry/2/Uniform Scale', 'true')
            if esc is not None and uni == 'false' and not esc.startswith('K:') and abs(float(esc) - 100) > 0.1:
                erros.append('SHAKE %s %s: estica a imagem (Uniform Scale desligado, escala %s)' % (c['tr'], tc(c['st']), esc))
            ms = p.get('Motion/AE.ADBE Motion/1/Scale', '100')
            if not ms.startswith('K:') and float(ms) < 110:
                erros.append('SHAKE %s %s: borda preta (Motion Scale %s, precisa >= 110)' % (c['tr'], tc(c['st']), ms))
    mats = sorted([c for c in cl if c['nome'] == 'Color Matte'], key=lambda c: (c['tr'], c['st']))
    for a, b in zip(mats, mats[1:]):
        if a['tr'] == b['tr'] and abs(b['st'] - a['en']) < 0.02:
            erros.append('FLASH %s %s: duas cores solidas coladas (use uma so, com fade out)' % (a['tr'], tc(a['st'])))
    if erros:
        print('ERROS: %d' % len(erros))
        for e in erros:
            print('  ' + e)
        sys.exit(1)
    print('OK: impactos, shakes e flashes certos')


if __name__ == '__main__':
    main()
