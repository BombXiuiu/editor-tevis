"""Le o Preset de musicas (projeto do Premiere) SEM abrir o Premiere e lista, em ordem de tempo,
os marcadores (secoes e check marks) e as musicas com o trecho exato que ele cortou.

Uso:
  python preset_musicas.py                 -> le Desktop\\Arquivos\\PRESET DE MUSICA\\*.prproj
  python preset_musicas.py <arquivo.prproj> [--json saida.json]

Cada musica sai com: faixa, inicio na sequencia, in/out no arquivo (segundos), duracao, volume do clipe (dB),
caminho do arquivo e os marcadores que caem em cima dela (check marks) + marcadores do proprio clipe.
"Secao" = ultimo marcador da sequencia que comeca antes da musica e nao esta em cima de outra musica.
So le: nunca grava no projeto.
"""
import sys, os, gzip, json, math, glob
import xml.etree.ElementTree as ET

TPS = 254016000000  # ticks por segundo (Premiere)
ZERO = 0.17782794100389228  # Level interno que vale 0 dB
PASTA_PADRAO = os.path.join(os.path.expanduser('~'), 'Desktop', 'Arquivos', 'PRESET DE MÚSICA')


def achar_projeto(arg):
    if arg:
        return arg
    cands = [p for p in glob.glob(os.path.join(PASTA_PADRAO, '*.prproj')) if '.backup' not in p]
    if not cands:
        sys.exit('ERRO: nenhum .prproj em ' + PASTA_PADRAO)
    return max(cands, key=os.path.getmtime)


def carregar(arq):
    with open(arq, 'rb') as f:
        dados = f.read()
    if dados[:2] == b'\x1f\x8b':
        dados = gzip.decompress(dados)
    return ET.fromstring(dados)


def ler(arq):
    root = carregar(arq)
    by_id, by_uid = {}, {}
    for el in root:
        if 'ObjectID' in el.attrib:
            by_id[el.attrib['ObjectID']] = el
        if 'ObjectUID' in el.attrib:
            by_uid[el.attrib['ObjectUID']] = el

    def ref(el):
        if el is None:
            return None
        if 'ObjectRef' in el.attrib:
            return by_id.get(el.attrib['ObjectRef'])
        if 'ObjectURef' in el.attrib:
            return by_uid.get(el.attrib['ObjectURef'])
        return None

    def txt(el, path, d=None):
        x = el.find(path) if el is not None else None
        return x.text if x is not None and x.text is not None else d

    def marcadores(owner):
        out = []
        if owner is None:
            return out
        mk = ref(owner.find('.//MarkerOwner/Markers'))
        if mk is None:
            return out
        for m in mk.findall('./Markers/Marker'):
            me = ref(m.find('Second'))
            raw = txt(me, 'DVAMarker')
            if not raw:
                continue
            try:
                d = json.loads(raw)['DVAMarker']
            except Exception:
                continue
            ini = int(d.get('mStartTime', {}).get('ticks', 0)) / TPS
            dur = int(d.get('mDuration', {}).get('ticks', 0)) / TPS if isinstance(d.get('mDuration'), dict) else 0
            out.append({'t': round(ini, 3), 'dur': round(dur, 3), 'nome': d.get('mName', ''),
                        'comentario': d.get('mComment', ''), 'cor': d.get('mColorIndex')})
        return sorted(out, key=lambda x: x['t'])

    seqs = [el for el in by_uid.values() if el.tag == 'Sequence']
    if not seqs:
        sys.exit('ERRO: o projeto nao tem sequencia')
    # a sequencia do preset: a que tem mais clipes de audio
    def n_audio(sq):
        n = 0
        for tg in sq.findall('./TrackGroups/TrackGroup'):
            g = ref(tg.find('Second'))
            if g is not None and 'Audio' in g.tag:
                n += len(g.findall('./TrackGroup/Tracks/Track'))
        return n
    seq = max(seqs, key=n_audio)

    musicas = []
    for tg in seq.findall('./TrackGroups/TrackGroup'):
        grp = ref(tg.find('Second'))
        if grp is None or 'Audio' not in grp.tag:
            continue
        for i, tr in enumerate(grp.findall('./TrackGroup/Tracks/Track')):
            track = ref(tr)
            if track is None:
                continue
            for ti in track.findall('.//TrackItems/TrackItem'):
                it = ref(ti)
                cti = it.find('ClipTrackItem') if it is not None else None
                if cti is None:
                    continue
                t = cti.find('TrackItem')
                s = int(txt(t, 'Start', '0')) / TPS
                e = int(txt(t, 'End', '0')) / TPS
                sub = ref(cti.find('SubClip'))
                clip = ref(sub.find('Clip')) if sub is not None else None
                cin = int(txt(clip, './/InPoint', '0')) / TPS if clip is not None else 0.0
                src = ref(clip.find('.//Source')) if clip is not None else None
                media = ref(src.find('.//Media')) if src is not None else None
                caminho = txt(media, './/FilePath') or txt(media, './/ActualMediaFilePath') or ''
                db = None
                comps = ref(cti.find('ComponentOwner/Components'))
                if comps is not None:
                    for c in comps.findall('.//Component'):
                        ce = ref(c)
                        if ce is None or 'Volume' not in (txt(ce, 'FilterMatchName') or ''):
                            continue
                        for p in ce.findall('.//Params/Param'):
                            pe = ref(p)
                            if txt(pe, 'Name') == 'Level':
                                v = txt(pe, 'CurrentValue') or (txt(pe, 'StartKeyframe', ',0').split(',')[1])
                                try:
                                    v = float(v)
                                    db = round(20 * math.log10(v / ZERO), 1) if v > 0 else -99
                                except Exception:
                                    pass
                musicas.append({'faixa': 'A%d' % (i + 1), 'inicio': round(s, 3), 'fim': round(e, 3),
                                'in': round(cin, 3), 'out': round(cin + e - s, 3), 'dur': round(e - s, 3),
                                'nome': txt(sub, 'Name', '?'), 'arquivo': caminho, 'dB': db,
                                'marcas_do_clipe': [m['nome'] + (' — ' + m['comentario'] if m['comentario'] else '')
                                                    for m in marcadores(clip)]})
    musicas.sort(key=lambda x: (x['inicio'], x['faixa']))
    marks = marcadores(seq)

    # check marks = marcadores da sequencia que caem em cima da musica; secao = ultimo marcador "solto" antes dela
    def em_cima(m, mu):
        return mu['inicio'] - 0.02 <= m['t'] < mu['fim'] - 0.02
    # marcador no 1o segundo de uma musica tambem abre secao (no Vegas/Premiere ele nunca cai no frame exato;
    # ex.: FIM DE VIDEO fica 0,06 s depois do inicio da Fallen Down). teste-023
    TOL = 1.0
    soltos = [m for m in marks if not any(em_cima(m, mu) and m['t'] > mu['inicio'] + TOL for mu in musicas)]
    for mu in musicas:
        cm = [m for m in marks if em_cima(m, mu)]
        mu['check_marks'] = [m['nome'] + (' — ' + m['comentario'] if m['comentario'] else '') for m in cm]
        antes = [m for m in soltos if m['t'] <= mu['inicio'] + TOL]
        mu['secao'] = antes[-1]['nome'] if antes else ''
    return {'projeto': arq, 'sequencia': txt(seq, 'Name', '?'), 'marcadores': marks, 'musicas': musicas}


def mmss(s):
    return '%d:%05.2f' % (int(s // 60), s % 60)


def main():
    args = [a for a in sys.argv[1:]]
    saida = None
    if '--json' in args:
        k = args.index('--json')
        saida = args[k + 1]
        del args[k:k + 2]
    arq = achar_projeto(args[0] if args else None)
    r = ler(arq)
    if saida:
        with open(saida, 'w', encoding='utf-8') as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
    print('PRESET:', r['projeto'], '| sequencia:', r['sequencia'])
    print('%d marcadores, %d musicas' % (len(r['marcadores']), len(r['musicas'])))
    secao = None
    for mu in r['musicas']:
        if mu['secao'] != secao:
            secao = mu['secao']
            print('\n== %s ==' % (secao or '(sem secao)'))
        extra = []
        if mu['check_marks']:
            extra.append('check: ' + ' | '.join(mu['check_marks']))
        if mu['marcas_do_clipe']:
            extra.append('clipe: ' + ' | '.join(mu['marcas_do_clipe']))
        print('  %s %s  in %s out %s (%.1f s)  %s dB  %s%s' % (
            mu['faixa'], mmss(mu['inicio']), mmss(mu['in']), mmss(mu['out']), mu['dur'],
            mu['dB'] if mu['dB'] is not None else '?', os.path.basename(mu['arquivo']) or mu['nome'],
            ('  [' + '; '.join(extra) + ']') if extra else ''))
        if mu['arquivo'] and not os.path.exists(mu['arquivo']):
            print('     AVISO: arquivo nao encontrado: ' + mu['arquivo'])


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
