# EXEMPLO (12-12 Tevis, 13/12): planejador da trilha usado neste video. Os blocos (tempo, momento, musicas), os buracos
# (propaganda, SFX emocional) e os caminhos de entrada (preset.json, dump) sao DESTE video: copie e troque para o video novo.
# Saida: plano_trilha.csv (ini,fim,inp,level,tipo,nome,arquivo,momento) -> virar trilha.txt para colocar_trilha.jsx.
"""Monta o plano da trilha: blocos -> musicas em ordem (tamanho do preset), cortes da decupagem, buracos (transicoes,
SFX emocional). Mede a media de cada trecho e calcula o Level. Grava plano_trilha.csv e imprime a tabela."""
import json, subprocess, re, sys
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
A = os.path.join(os.path.expanduser("~"), "Desktop", "Arquivos")
pre = json.load(open(S + r'\preset.json', encoding='utf-8'))['musicas']
P = {}
for m in pre:
    P.setdefault(m['nome'], m)
EPI = {
 'Thrill of the Chase': (A + r'\JOGO\09 Momento de desafio\MÚSICAS COM COPYRIGHT (Epidemic)\ES_Thrill of the Chase - Dream Cave.mp3', 7.0),
 'Highest Gear': (A + r'\EMOÇÃO\08 Momento de empolgação\MÚSICAS COM COPYRIGHT (Epidemic)\ES_Highest Gear - Brightarm Orchestra.mp3', 1.0),
 'Nothing Can Conquer': (A + r'\EMOÇÃO\08 Momento de empolgação\MÚSICAS COM COPYRIGHT (Epidemic)\ES_Nothing Can Conquer Us Now - Christian Andersen.mp3', 64.0),
 'Cinematic Quest': (A + r'\JOGO\09 Momento de desafio\MÚSICAS COM COPYRIGHT (Epidemic)\ES_Cinematic Quest - Dream Cave.mp3', 14.0),
}
# cortes da decupagem (inicio dos clipes de voz)
cuts = sorted({round(float(l.split('|')[2]), 3) for l in open(S + r'\dump_rev2.txt', encoding='utf-8') if l.startswith('CLIP|A2|')})
fim_seq = max(float(l.split('|')[3]) for l in open(S + r'\dump_rev2.txt', encoding='utf-8') if l.startswith('CLIP|A2|'))
def snap(t):
    c = min(cuts, key=lambda x: abs(x - t))
    return c if abs(c - t) < 2.5 else t
# buracos: musica para (transicao da propaganda / SFX triste)
HOLES = [(189.38, 191.33), (376.53, 378.48), (542.73, 544.68), (708.32, 710.27), (141.97, 145.37), (419.2, 426.87)]
# blocos: inicio, momento, musicas (P=preset, E=epidemic)
B = [
 (71.0, 'chegou sem nada, ve as meninas ricas, o plano', ['P:Sneaky Snooper (Jason Shaw) - Background Music (HD) [lAX8c9p9bHI]', 'P:Hidden Agenda [IFNerD315hU]']),
 (101.0, 'elas desumildes, "vaza", podres de ricas', ['P:Scheming Weasel Faster (Kevin Macleod) - Background Music (HD) [Xi69bI9vKDg]', 'P:Marty Gots a Plan [RhRNWAbeBpE]', 'P:Funny Quirky Comedy (Free Download Background Music)']),
 (145.4, '"sou admin", pede qualquer coisa, "vou recompensar"', ['P:Sneaky Adventure [2SppruC0G5k]', 'P:Path to Follow – Jingle Punks (No Copyright Music) [CEek1N4wSHA]', 'P:Grandpa_s House - The Legend of Zelda The Wind Waker', 'P:Nangoku Kaze desu ga, Nani ka']),
 (191.33, 'a condicao: desafio impossivel, "elas tao me zoando"', ['P:Gossip Talk', 'P:Undertale OST - Sans', 'P:Sonic Mania OST - Mirage Saloon']),
 (221.0, '"vou provar", plano de revelar no final', ['P:In the Hall of the Mountain King - Background Music (HD)']),
 (246.5, 'subindo, ultima area em vez do macaco', ['P:Under_the_Marquee', 'P:Conker_s Bad Fur Day Windy & Co.', 'P:The Legend of Zelda The Wind Waker - Outset Island [Remix]']),
 (278.0, 'velocidade infinita, corrida', ['E:Thrill of the Chase']),
 (305.0, 'ultima area, ovo mais valioso, "imagina a reacao"', ['E:Cinematic Quest']),
 (343.9, 'volta pro spawn: "elas estao lascadas", ovo maior que o mapa', ['P:Wii Shop Channel Main Theme', 'P:Monkeys Spinning Monkeys']),
 (378.48, 'nerd pede os pets, elas ladronas', ['P:Gossip Talk', 'P:Patrick Patrikios Forget Me Not', 'P:Sneaky Adventure [2SppruC0G5k]']),
 (426.87, 'namorado, briga, "vou ter que intervir"', ['P:Ghostpocalypse (Action Music) - Background Music (HD)', 'P:NARUTO TENSÃO', 'P:Gohma Appears - The Legend of Zelda The Wind Waker HD [OST]']),
 (488.6, 'cheguei: "pobrinho", mostra o ovo, "lindinho", interesseiras', ['P:Música de Elevador - [Efeitos Sonoros Nerzinho]', 'P:Lynn Music Boulangerie - Background Music (HD) [1qAcxy8whyE]', 'P:Shop - The Legend of Zelda Ocarina of Time']),
 (544.68, 'briga pelo ovo, nerd quer falar, elas desesperadas', ['P:Dream Speedrun']),
 (611.0, 'nerd conta o golpe da conta', ['P:Gossip Talk', 'P:Sneaky Snooper (Jason Shaw) - Background Music (HD) [lAX8c9p9bHI]', 'P:Fluffing a Duck [6hBDh3dRvLc]', 'P:Sonic Mania OST - Mirage Saloon', 'P:Marty Gots a Plan [RhRNWAbeBpE]', 'P:Undertale OST - Sans']),
 (664.0, '"aprenda a ser malandro", vou intervir, banidas', ['P:In the Hall of the Mountain King - Background Music (HD)', 'P:NARUTO TENSÃO', 'P:Mick Gordon - The Only Thing They Fear Is You (DOOM Eternal OST)']),
 (710.27, 'voando com o ovo, "hacker?", "gatao"', ['E:Highest Gear']),
 (755.0, 'revelacao: "sou um administrador", reacao, planeta', ['P:ES_The Great War - Jon Bjork']),
 (790.0, '"voce vai ver so": elas perdem tudo, Barraban', ['P:MEGALOVANIA - 320', 'P:068. Death By Glamour (UNDERTALE Soundtrack) - Toby Fox - 320', 'P:Undertale OST - Spider Dance']),
 (820.0, 'sobrou o nerd, ganha o pet, licao, fim', ['E:Nothing Can Conquer', 'P:Undertale OST - Fallen Down']),
]
def mean_db(f, ss, dur):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-ss', '%.2f' % ss, '-t', '%.2f' % dur, '-i', f, '-af', 'volumedetect', '-f', 'null', 'NUL'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    m = re.search(r'mean_volume: (-?[\d.]+)', r.stderr)
    return float(m.group(1)) if m else -20.0
rows = []
for i, (t0, mom, songs) in enumerate(B):
    t0 = snap(t0)
    t1 = snap(B[i + 1][0]) if i + 1 < len(B) else fim_seq
    t = t0
    for s in songs:
        if t >= t1 - 1:
            break
        kind, nome = s.split(':', 1)
        if kind == 'P':
            m = P[nome]; f, inp, dur = m['arquivo'], m['in'], m['dur']; tipo = 'preset'
        else:
            f, inp = EPI[nome]; dur = 300.0; tipo = 'epidemic'
        if nome.startswith('ES_'): tipo = 'epidemic'
        if nome == 'Nothing Can Conquer': dur = 30.0
        if s == songs[-1]:
            end = t1
        else:
            end = min(t + dur, t1)
            end = snap(end) if snap(end) <= t + dur else end
        end = min(end, t + dur, t1) if s != songs[-1] else min(t1, t + dur)
        # buracos
        segs = [(t, end)]
        for h0, h1 in HOLES:
            ns = []
            for a, b in segs:
                if h1 <= a or h0 >= b:
                    ns.append((a, b))
                else:
                    if h0 > a: ns.append((a, h0))
                    if h1 < b: ns.append((h1, b))
            segs = ns
        mdb = mean_db(f, inp, min(dur, end - t))
        lvl = (-37 if tipo == 'epidemic' else -27) - mdb
        off = 0.0
        for a, b in segs:
            if b - a > 0.5:
                rows.append((a, b, inp + (a - t), lvl, tipo, nome, f, mom))
        t = end
import csv
with open(S + r'\plano_trilha.csv', 'w', encoding='utf-8', newline='') as fo:
    w = csv.writer(fo)
    w.writerow(['ini', 'fim', 'inp', 'level', 'tipo', 'nome', 'arquivo', 'momento'])
    for r in rows:
        w.writerow(['%.3f' % r[0], '%.3f' % r[1], '%.3f' % r[2], '%.1f' % r[3], r[4], r[5], r[6], r[7]])
def tc(x): return '%d:%05.2f' % (x // 60, x % 60)
for r in rows:
    print('%s-%s  %-6s lvl %5.1f  in %6.2f  %s' % (tc(r[0]), tc(r[1]), r[4][:6], r[3], r[2], r[5][:45]))
print('fim seq', tc(fim_seq), 'pecas', len(rows))
