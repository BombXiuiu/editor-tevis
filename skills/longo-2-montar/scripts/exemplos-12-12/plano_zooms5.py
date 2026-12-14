# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
# Plano v5 (12-12 Tevis): revisao 4 do editor 2 (4:12-11:42). Refaz do clipe 211 (11:42:28) ao fim.
# Novidades: lendo fala de personagem = foco no jogo; falando com o publico = webcam inteira;
# sem engasgo: cena seguinte na mesma camada comeca onde a anterior terminou (escala e velocidade);
# composicao: webcam a esquerda, elemento a direita (keys_dest); zoom comico no nerd.
import json, re
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plano_zooms3.py"), encoding="utf-8").read()
exec(src.split("plano = []; lin = []")[0])
K0 = 211
def tc(f): return "00:%02d:%02d:%02d" % (f // 3600, (f // 60) % 60, f % 60)
F0 = ini[K0]

def herm(u, p0, p1, m0, m1):
    """hermite cubico: m0/m1 = inclinacao em unidades por trecho inteiro"""
    h00 = 2*u**3 - 3*u**2 + 1; h10 = u**3 - 2*u**2 + u; h01 = -2*u**3 + 3*u**2; h11 = u**3 - u**2
    return h00*p0 + h10*m0 + h01*p1 + h11*m1

def kz(ts, sfun, cfun, cam=False):
    ks = []
    for t in ts:
        s = sfun(t); c = cfun(t)
        if cam: c = (c[0] - (CAM_D[0] - 0.5) / s, c[1] - (CAM_D[1] - 0.5) / s)
        px, py = pos_center(clamp_fc(c, s), s)
        ks.append([t, round(s * 100, 2), round(px, 5), round(py, 5)])
    return ks

def suave(dur, c, s0=1.40, s1=None, cam=False):
    """zoom suave 140->157 (ou continua de s0 ate s0*1,08), alvo fixo"""
    if s1 is None: s1 = s0 + 0.17 if s0 < 1.41 else s0 * 1.08
    return kz(amostras(dur, rapido=0, p2=0.2), lambda t: s0 + (s1 - s0) * bez(t / dur), lambda t: c, cam)

def dest(dur, c, s0=None, cam=True):
    if s0 is None: return keys_dest(dur, c)
    return suave(dur, c, s0, s0 * 1.08, cam)

def dois_tempos(dur, d1, c1, c2, s0=1.40, s_mid=1.57, k2=1.28, T2=1.5, cam=False):
    """zoom em 2 tempos SEM engasgo: o 2o tempo nasce com a velocidade do 1o (hermite) e o
    enquadramento desliza junto. d1 = onde comeca o 2o tempo (s)."""
    D = dur
    def s1f(t): return s0 + (s_mid - s0) * bez(t / D)
    sa = s1f(d1); h = 1e-3
    v = (s1f(d1) - s1f(d1 - h)) / h            # velocidade no fim do 1o tempo (por s)
    T2 = min(T2, (D - d1) * 0.75); sb = sa * k2; send = sa * (k2 + 0.04)
    def sf(t):
        if t <= d1: return s1f(t)
        tau = t - d1
        if tau <= T2: return herm(tau / T2, sa, sb, v * T2, 0)
        return sb + (send - sb) * bez((tau - T2) / max(D - d1 - T2, 0.01), s0=0)
    def cf(t):
        if t <= d1: return c1
        f = min(1, (sf(t) - sa) / max(send - sa, 1e-6))
        return (lerp(c1[0], c2[0], f), lerp(c1[1], c2[1], f))
    ts = sorted(set(amostras(D, rapido=0, p2=0.2) + [round(d1 + x, 4) for x in (0, 1/30, 2/30, 0.1, 0.2, 0.3) if d1 + x < D]))
    return kz(ts, sf, cf, cam)

# --- webcam do canto com estado (escala, x): nunca pula num corte
WS0 = (53.0, WP[0])
def rapido(dur, st):
    s0, x0 = st; t1 = 0.3667; ks = []
    for t in amostras(dur, rapido=t1 + 0.2, p1=1 / 30, p2=0.2):
        if t <= t1: f = bez(t / t1); s = s0 + 5.0022 * f; x = x0 + 0.02432 * f
        else: f = bez((t - t1) / (dur - t1)); s = s0 + 5.0022 + 0.9978 * f; x = x0 + 0.02432 + 0.00485 * f
        ks.append([t, round(s, 3), round(x, 5), WP[1]])
    return ks, (ks[-1][1], ks[-1][2])
def parado(dur, st): return [[0, st[0], st[1], WP[1]], [round(dur - 1/60, 4), st[0], st[1], WP[1]]]

# --- webcam inteira: in / out; colada na anterior = comeca onde ela terminou
def inteira(dur, var, s_ini=None):
    ks = []
    for t in amostras(dur, rapido=1.0, p1=1 / 30, p2=0.2):
        if var == 'inA':
            t1 = min(0.42, dur * 0.4)
            s = lerp(100, 116.6, bez(t / t1)) if t <= t1 else lerp(116.6, 120, bez((t - t1) / (dur - t1)))
        elif var == 'inB': s = lerp(110, 123, bez(t / dur))
        elif var == 'out': a = s_ini or 120; s = lerp(a, a - 18 * a / 120, bez(t / dur, s0=1.6, i0=0.2))
        elif var == 'outB': a = s_ini or 116.7; s = lerp(a, a - 11 * a / 116.7, bez(t / dur, s0=1.6, i0=0.2))
        elif var == 'F': s = 100 + 15 * bez(t / dur)
        if s_ini is not None and var in ('inA', 'inB'): s += s_ini - (100 if var == 'inA' else 110)
        ks.append([t, round(s, 2), 0.5, 0.5])
    return ks

# ---------------- roteiro (revisao 4): clipe(s) -> cena
# P parada | R rapido | Rs rapido+shake | I inteira | E zoom no jogo sem webcam | D zoom no jogo com webcam
# (c = ponto do jogo que fica em destaque; D poe o ponto a direita da webcam) | L balao em 2 tempos
# "a-b" junta clipes; "k/2" divide o clipe em 2 pedacos (pausa da fala)
ROT = [
 ("211", "P", None, "comando de admin, elas competindo"),
 ("212-213/1", "R", None, "eu voando / bacon voando no ovo"),
 ("213/2", "D", (0.47, 0.40), "ovo desse tamanho, meu Deus"),
 ("214", "I", None, "carregando um meteoro? Eu sou o Superman"),
 ("215", "L", ((0.58, 0.46), (0.60, 0.44), "quase"), "voce e hacker, bacon? (le) / Quase isso"),
 ("216", "E", (0.48, 0.70, 0.925, 1.60), "Hacker. (le, menina roxa; ela esta embaixo: libera ate y 0,925)"),
 ("217", "Dr", (0.51, 0.30), "Hacker lindinho? Ate voce? (le + reage)"),
 ("218", "I", None, "ate ela interesseira (publico)"),
 ("219", "E", (0.34, 0.32), "Hacker gatao. (le)"),
 ("220", "R", None, "achando que eu sou hacker"),
 ("221/1", "I", None, "pra voce elogiar um hacker"),
 ("221/2", "I", None, "so porque eu tenho coisa, gatao"),
 ("222", "E", (0.50, 0.35), "Vamos jogar mais uma? (le)"),
 ("223", "R", None, "ja ta me chamando pra jogar"),
 ("224", "I", None, "eu vou revelar tudo agora"),
 ("225", "D", (0.50, 0.42), "sou um admin (mensagem dele)"),
 ("226-227", "E", (0.48, 0.50), "so o que? (reacao delas)"),
 ("228", "I", None, "ja ta falando mentira (publico)"),
 ("229", "P", None, "um dos melhores pets"),
 ("230", "R", None, "maior tamanho de todos"),
 ("231-232", "E", (0.50, 0.48), "o tamanho dele, um planeta (ovo)"),
 ("233-235", "D2", ((0.45, 0.40), (0.50, 0.34)), "reacao desses tres / Mano, o que? / olha a reacao"),
 ("236", "I", None, "eu tambem ficaria com essa reacao"),
 ("237", "R", None, "o zoom do jogo nem permite"),
 ("238", "D", (0.47, 0.38), "O que e isso, velho? (le)"),
 ("239", "P", None, "eu posso voar"),
 ("240", "R", None, "negocio gigantesco, muito estranho"),
 ("241", "E", (0.50, 0.36), "admin entao / desculpa gato (le)"),
 ("242", "R", None, "voces zombaram e foram desumildes"),
 ("243", "E", (0.33, 0.52), "desses pets (o pet)"),
 ("244", "D", (0.50, 0.38), "roubaram do nerd"),
 ("245", "P", None, "tudo sumir"),
 ("246", "R", None, "para de mentir, nem adianta chorar"),
 ("247", "D", (0.53, 0.42), "pets que roubaram do nerd"),
 ("248", "I", None, "se exibem, falam que sao ricas"),
 ("249", "I", None, "vao perder tudo agora"),
 ("250", "Rs", None, "Barraban! (shake)"),
 ("251", "I", None, "sobrou apenas o nerd (publico; o nerd sai do quadro)"),
 ("252", "I", None, "adivinha pra quem eu vou dar"),
 ("253", "E", (0.50, 0.45), "gigante (o pet)"),
 ("254", "D", (0.48, 0.42), "voce, meu amigo, humilde"),
 ("255", "R", None, "elas aproveitaram da sua bondade"),
 ("256", "Dc", (0.50, 0.42), "tem que ficar ligeiro, nerd (comico)"),
 ("257", "I", None, "baniu elas? claro que sim"),
 ("258", "R", None, "consigo enviar pets, enviei"),
 ("259", "E", (0.58, 0.42), "ja pegou, na mao dele"),
 ("260", "R", None, "duplicou, eu e voce tem"),
 ("261-263", "F", None, "fim: licao + se inscreve"),
]

def splits2(f0, f1):  # divide numa pausa perto do meio
    ws = [w for w in W if f0 + 45 <= w[0] <= f1 - 45]; alvo = (f0 + f1) / 2; best = None
    for x, y in zip(ws, ws[1:]):
        nota = -abs(y[0] - alvo) / 60 + (y[0] - x[1]) / 30 + (0.6 if re.search(r"[.?!,]$", x[2]) else 0)
        if best is None or nota > best[0]: best = (nota, int(y[0]) - 2)
    return best[1] if best else int(alvo)

cenas = []
for rng, modo, prm, txt in ROT:
    parte = None
    if "/" in rng: rng, parte = rng.split("/"); parte = int(parte)
    a, b = (rng.split("-") + [None])[:2]; a = int(a); b = int(b) if b else a
    f0, f1 = ini[a], fim[b]
    if parte is not None:
        sp = splits2(ini[b], fim[b])
        if parte == 1: f1 = sp
        else: f0 = sp
    cenas.append(dict(modo=modo, prm=prm, f0=f0, f1=f1, txt=txt))
for x, y in zip(cenas, cenas[1:]): assert x['f1'] == y['f0'], (tc(x['f1']), tc(y['f0']))
assert cenas[0]['f0'] == F0

plano = []; pecas = []; lin = []
def addz(tipo, f0, f1, ks, esconde, txt, wkeys=None, canto=False, faixa='g'):
    plano.append(dict(tipo=tipo, f0=f0, f1=f1, faixa=faixa, esconde=esconde, keys=ks, canto=canto, wkeys=wkeys))
    lin.append("%s %-5s %5.2fs  %s->%s%s  %s" % (tc(f0), tipo, (f1 - f0) / 60, ks[0][1], ks[-1][1], " (webcam %s->%s)" % (wkeys[0][1], wkeys[-1][1]) if wkeys else "", txt))
def addw(modo, f0, f1, ks, txt, shake=False, var=None):
    pecas.append(dict(modo=modo, f0=f0, f1=f1, keys=ks, shake=shake, var=var))
    lin.append("%s web-%-2s %5.2fs  %s%s  %s" % (tc(f0), modo, (f1 - f0) / 60, (var or "") + (" %s->%s" % (ks[0][1], ks[-1][1]) if ks else ""), " +shake" if shake else "", txt))

ws = WS0          # estado da webcam do canto (fim da ultima cena em que ela aparecia)
ult = None         # ultima cena: ('I', escala final) | ('Z', escala final) | ('W',)
nin = 0; nI = 0
for c in cenas:
    m, f0, f1, dur = c['modo'], c['f0'], c['f1'], (c['f1'] - c['f0']) / 60
    if m == 'P':
        ks = parado(dur, ws) if ws != WS0 else None
        addw('Q' if ks else 'P', f0, f1, ks, c['txt']); ult = ('W',)
    elif m in ('R', 'Rs'):
        ks, ws = rapido(dur, ws); addw('R', f0, f1, ks, c['txt'], shake=(m == 'Rs')); ult = ('W',)
    elif m in ('I', 'F'):
        if m == 'F': var = 'F'; ks = inteira(dur, 'F')
        elif ult and ult[0] == 'I' and ult[2] == 'in':
            var = 'out' if ult[1] >= 119.5 and ult[1] < 121 else 'outB'; ks = inteira(dur, var, ult[1])
        elif ult and ult[0] == 'I' and ult[2] == 'out':
            var = 'inA'; ks = inteira(dur, var, ult[1])
        else:
            var = ['inA', 'out', 'inB', 'outB'][nI % 4]; nI += 1
            ks = inteira(dur, var)
        addw('I' if m == 'I' else 'F', f0, f1, ks, c['txt'], var=var)
        ult = ('I', ks[-1][1], 'in' if var.startswith('in') else 'out'); ws = WS0
    else:  # zooms no jogo
        cola = ult[1] / 100 if ult and ult[0] == 'Z' and ult[1] <= 172 else None   # colado em zoom parecido: continua dele (zoom muito fechado antes = corte claro, recomeca)
        if m == 'E':
            g = globals(); y1 = g['Y1']; pr = c['prm']
            sz = pr[3] if len(pr) == 4 else 1.40
            if len(pr) >= 3: g['Y1'] = pr[2]; pr = pr[:2]
            ks = suave(dur, pr, cola or sz, None if cola or sz == 1.40 else sz * 1.09); g['Y1'] = y1; addz('elem', f0, f1, ks, True, c['txt']); ws = WS0
        elif m == 'L':
            c1, c2, pal = c['prm']; sp = ponto_split(f0, f1, pal); d1 = (sp - f0) / 60
            ks = dois_tempos(dur, d1, c1, c2, s0=cola or 1.40)
            addz('leg', f0, f1, ks, True, c['txt'])
            addz('slide', sp, f1, keys_slide((f1 - sp) / 60), False, c['txt'] + " (webcam entra)", canto=True, faixa='w')
            ws = WS0
        elif m == 'D2':
            c1, c2 = c['prm']; sp = ini[int("234")]; d1 = (sp - f0) / 60
            s0 = cola or 1.45; ks = dois_tempos(dur, d1, c1, c2, s0=s0, s_mid=s0 + 0.12, k2=1.12, T2=1.4, cam=True)
            wk = parado(dur, ws); addz('dest', f0, f1, ks, False, c['txt'], wkeys=wk)
        else:  # D (webcam parada no estado atual), Dr (webcam rapido), Dc (comico: zoom forte no rosto + rapido)
            if m == 'Dc': ks = kz(amostras(dur, rapido=0, p2=0.2), lambda t: 1.75 + 0.22 * bez(t / dur), lambda t: c['prm'], True)
            else: ks = dest(dur, c['prm'], cola)
            if m == 'D': wk = parado(dur, ws)
            else: wk, ws = rapido(dur, ws)
            addz('dest', f0, f1, ks, False, c['txt'], wkeys=wk)
        ult = ('Z', plano[-2 if m == 'L' else -1]['keys'][-1][1])

# confere: nenhuma peca de webcam V2 em cima de zoom que esconde; todo trecho coberto
cobre = [(p['f0'], p['f1']) for p in plano if p['esconde'] or p['tipo'] == 'dest']
for p in pecas:
    for a, b in cobre: assert not (a < p['f1'] and p['f0'] < b), ("sobreposto", tc(p['f0']))
# confere engasgo: escala da cena seguinte (mesma camada, colada) comeca onde a anterior terminou
salto = []
seq = sorted([(p['f0'], p['f1'], 'g', p['keys']) for p in plano if p['faixa'] == 'g'] + [(p['f0'], p['f1'], 'w', p['keys']) for p in pecas if p['keys'] and p['modo'] in ('I', 'F')])
for x, y in zip(seq, seq[1:]):
    if x[1] == y[0] and x[2] == y[2] and abs(x[3][-1][1] - y[3][0][1]) > 0.6: salto.append((tc(y[0]), x[3][-1][1], y[3][0][1]))
open(S + r"\plano_zooms5.js", "w", encoding="utf-8").write("var PLANO=" + json.dumps(plano) + ";var PECAS=" + json.dumps(pecas) + ";")
open(S + r"\plano_zooms5.txt", "w", encoding="utf-8").write("\n".join(sorted(lin)))
from collections import Counter
print(len(plano), "zooms", dict(Counter(p['tipo'] for p in plano)), "|", len(pecas), "cenas webcam", dict(Counter(p['modo'] for p in pecas)))
print("saltos de escala (zoom->zoom colados ou inteira->inteira):", salto)
print("\n".join(sorted(lin)))






