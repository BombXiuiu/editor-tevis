# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
# Plano de zooms v2 (12-12 Tevis), com a revisao do editor 2 (1:11-1:20). So do 1:20:28 em diante.
import json
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
keep = [tuple(map(int, l.split(','))) for l in open(S + r"\keep_v6.txt") if l.strip()]
ini = []; p = 0
for a, b in keep:
    ini.append(p); p += b - a
fim = ini[1:] + [p]

X0, X1, Y0, Y1 = 0.155, 0.945, 0.05, 0.92
CAM_D = (0.64, 0.47)

def clamp_fc(fc, s):
    h = 0.5 / s
    return (min(max(fc[0], X0 + h), X1 - h), min(max(fc[1], Y0 + h), Y1 - h))

def pos_center(fc, s):
    return (0.5 - (fc[0] - 0.5) * s, 0.5 - (fc[1] - 0.5) * s)

def bez(u, i0=1/3, s0=0.0, i1=1/3, s1=0.0):
    """curva temporal do Premiere (bezier) normalizada: u em 0..1 -> fracao 0..1.
    s0/s1 = velocidade normalizada (1 = velocidade media do trecho), i0/i1 = influencia."""
    P1 = (i0, s0 * i0); P2 = (1 - i1, 1 - s1 * i1)
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        x = 3 * (1 - m) ** 2 * m * P1[0] + 3 * (1 - m) * m * m * P2[0] + m ** 3
        if x < u: lo = m
        else: hi = m
    m = (lo + hi) / 2
    return 3 * (1 - m) ** 2 * m * P1[1] + 3 * (1 - m) * m * m * P2[1] + m ** 3

def amostras(dur, rapido=1.0, p1=0.05, p2=0.2):
    ts = []; t = 0.0
    while t < min(rapido, dur) - 1e-6: ts.append(round(t, 4)); t += p1
    while t < dur - 1e-6: ts.append(round(t, 4)); t += p2
    ts.append(round(dur - 1 / 60, 4))
    return sorted(set(ts))

def lerp(a, b, f): return a + (b - a) * f

# --- zoom suave no elemento / balao (padrao do editor 2): 140 -> 157 do comeco ao fim, alvo fixo no meio
def keys_suave(dur, c):
    fc = clamp_fc(c, 1.40)
    ks = []
    for t in amostras(dur, rapido=0, p2=0.2):
        s = 1.40 + 0.17 * bez(t / dur)
        px, py = pos_center(fc, s)
        ks.append([t, round(s * 100, 2), round(px, 5), round(py, 5)])
    return ks

# --- preset "dinheiro e velocidade roube um ovo" (343 -> 445 em 0,933 s -> 521 no fim)
DIN = [(343.0, 1.7135416269302368, -0.70370370149612427),
       (445.076263427734, 2.2218291465982776, -1.2015433451334989),
       (521.0, 2.599895715713501, -1.5718387365341187)]
def keys_dinheiro(dur, k=DIN, t1=0.9333):
    ks = []
    for t in amostras(dur, rapido=t1 + 0.3, p1=1 / 30, p2=0.2):
        if t <= t1: a, b, f = k[0], k[1], bez(t / t1, s0=0, i1=1/6, s1=1)
        else: a, b, f = k[1], k[2], bez((t - t1) / (dur - t1), i0=1/6, s0=1, s1=0)
        ks.append([t, round(lerp(a[0], b[0], f), 2), round(lerp(a[1], b[1], f), 5), round(lerp(a[2], b[2], f), 5)])
    return ks

# --- botao da HUD (slow mode): mesma curva do preset, escala menor, alvo puxado para dentro
def keys_botao(dur, a, S=(1.5, 2.1, 2.25), t1=0.9333):
    ks = []
    for t in amostras(dur, rapido=t1 + 0.3, p1=1 / 30, p2=0.2):
        if t <= t1: s = lerp(S[0], S[1], bez(t / t1, s0=0, i1=1/6, s1=1))
        else: s = lerp(S[1], S[2], bez((t - t1) / (dur - t1), i0=1/6, s0=1, s1=0))
        d = [min(max(0.35, 1 - (1 - a[0]) * s), a[0] * s), min(max(0.6, 1 - (1 - a[1]) * s), a[1] * s)]
        ks.append([t, round(s * 100, 2), round(d[0] - (a[0] - 0.5) * s, 5), round(d[1] - (a[1] - 0.5) * s, 5)])
    return ks

# --- destaque (regra do editor 1, sem mudanca): 145 -> 157 em 1,6 s, depois +3
def keys_dest(dur, c):
    ks = []
    for t in amostras(dur, rapido=1.6, p1=0.1, p2=0.4):
        t1 = min(1.6, dur)
        s = 1.45 + 0.12 * (1 - (1 - min(t, t1) / t1) ** 3) + (0.03 * (t - t1) / max(dur - t1, 0.01) if t > t1 else 0)
        fc = clamp_fc((c[0] - (CAM_D[0] - 0.5) / s, c[1] - (CAM_D[1] - 0.5) / s), s)
        px, py = pos_center(fc, s)
        ks.append([t, round(s * 100, 2), round(px, 5), round(py, 5)])
    return ks

def keys_cam(dur, s1):
    return [[t, round(100 + (s1 - 100) * bez(t / dur), 2), 0.5, 0.5] for t in amostras(dur, rapido=0, p2=0.3)]

# --- preset "webcam zoom rapido" (V2): 53 -> 58 em 0,367 s -> 59 no fim do trecho
WP = (0.18281249701976776, 0.38333332538604736)
def keys_rapido(dur, t1=0.3667):
    ks = []
    for t in amostras(dur, rapido=t1 + 0.2, p1=1 / 30, p2=0.2):
        if t <= t1: f = bez(t / t1, i0=1/3); s = lerp(53, 58.0022, f); x = lerp(WP[0], 0.20712878719083935, f)
        else: f = bez((t - t1) / (dur - t1)); s = lerp(58.0022, 59, f); x = lerp(0.20712878719083935, 0.21197916567325592, f)
        ks.append([t, round(s, 3), round(x, 5), WP[1]])
    return ks

# leg/elem viram "suave". c = ponto que fica no meio (balao: desce para pegar o personagem junto)
Z = [
 ('leg', 22, 22, (0.50, 0.44), "chat delas"),
 ('leg', 23, 23, (0.53, 0.44), "Ai amiga, tamo muito ricas"),
 ('elem', 24, 24, (0.50, 0.46), "essa daqui tem os melhores pets"),
 ('cam', 27, 27, 112, "vao receber os melhores pets do jogo"),
 ('leg', 28, 28, (0.53, 0.43), "Olha quem chegou"),
 ('leg', 29, 29, (0.53, 0.42), "skin de bacon / Sai!"),
 ('leg', 30, 30, (0.48, 0.41), "Vaza"),
 ('elem', 37, 37, (0.42, 0.38), "os pets delas"),
 ('elem', 38, 38, (0.42, 0.46), "um divino"),
 ('elem', 41, 41, (0.53, 0.40), "o tamanho desse pet"),
 ('leg', 44, 44, (0.55, 0.40), "foi ver os nossos bichinhos KKKK"),
 ('cam', 46, 46, 112, "Mal elas sabem que eu sou um admin"),
 ('leg', 48, 48, (0.50, 0.47), "minha mensagem: me da qualquer coisinha"),
 ('leg', 52, 52, (0.50, 0.44), "Hum, deixa eu pensar"),
 ('leg', 53, 53, (0.47, 0.47), "da nada nao, miga"),
 ('leg', 56, 56, (0.48, 0.44), "mas com uma condicao"),
 ('leg', 59, 60, (0.50, 0.44), "vai ser humilde / vou dar o meu melhor"),
 ('leg', 62, 62, (0.50, 0.42), "pegar um ovo do macaco"),
 ('din', 68, 68, None, "so tenho 10 de velocidade e zero de dinheiro"),
 ('cam', 74, 74, 112, "vou revelar que eu sou o Tete"),
 ('leg', 75, 75, (0.40, 0.50), "essa aqui esta rindo / escadinha?"),
 ('elem', 82, 82, (0.50, 0.50), "painel: velocidade de 10 para infinito"),
 ('din', 83, 83, None, "numero enorme de velocidade"),
 ('botao', 84, 84, (0.06, 0.57), "desativar o slow mode"),
 ('elem', 92, 92, (0.50, 0.52), "painel de admin: o ovo mais valioso"),
 ('dest', 106, 106, (0.48, 0.32), "olha o tamanho disso"),
 ('dest', 109, 110, (0.45, 0.38), "Perai... isso?"),
 ('leg', 111, 111, (0.52, 0.44), "nerd: podem devolver meus pets?"),
 ('leg', 113, 113, (0.48, 0.47), "olha la quem ja voltou"),
 ('leg', 114, 115, (0.50, 0.45), "eu pedi pra voce voltar aqui..."),
 ('leg', 120, 120, (0.52, 0.45), "tadinho miga, nem tanto"),
 ('leg', 124, 125, (0.50, 0.44), "complicou meu relacionamento"),
 ('leg', 128, 128, (0.52, 0.42), "falei com seu namorado"),
 ('cam', 129, 129, 112, "explica: ela namorava um cara"),
 ('leg', 132, 132, (0.52, 0.47), "voce falou com o namorado dela?"),
 ('dest', 134, 134, (0.65, 0.50), "todo mundo vai sair na briga"),
 ('leg', 135, 136, (0.52, 0.42), "nerd: so devolve o roxo"),
 ('leg', 145, 145, (0.52, 0.42), "bem que sabia, voce e uma..."),
 ('leg', 151, 151, (0.48, 0.47), "conseguiu? pobrinho"),
 ('leg', 160, 160, (0.50, 0.38), "voce conseguiu isso lindinho?"),
 ('leg', 176, 176, (0.55, 0.42), "fala e eu te mato"),
 ('dest', 181, 181, (0.52, 0.45), "te dou esse ovo rarissimo, nerd"),
 ('leg', 190, 191, (0.58, 0.45), "nerd: me dariam uma conta"),
 ('leg', 194, 194, (0.58, 0.45), "nerd: precisava da minha conta primeiro"),
 ('cam', 195, 195, 112, "ele caiu no classico, meio gado"),
 ('leg', 199, 199, (0.56, 0.44), "nerd: eu fui muito bobo"),
 ('leg', 205, 205, (0.55, 0.45), "nerd: pegaram minha conta"),
 ('leg', 215, 215, (0.58, 0.48), "voce e hacker, bacon?"),
 ('cam', 225, 225, 112, "sim, eu sou um administrador"),
 ('dest', 233, 235, (0.48, 0.40), "a reacao desses tres"),
 ('elem', 243, 243, (0.42, 0.50), "desses pets que voces tanto amam"),
 ('cam', 249, 249, 112, "vao perder tudo agora"),
 ('dest', 254, 254, (0.50, 0.42), "voce, meu amigo, que foi humilde"),
 ('cam', 261, 263, 115, "fim: licao + se inscreve"),
]
# webcam zoom rapido (momento forte com a webcam no canto); shake=True quando algo acontece com ele
R = [
 (70, False, "Voce me da um desafio impossivel"),
 (76, True, "E comecou a subir em cima de mim"),
 (88, False, "iriam pensar que eu era um hacker"),
 (94, False, "imagina quando elas veem isso, vao ficar malucas"),
 (119, False, "nao e possivel que eu to vendo isso"),
 (123, False, "Eu nao acredito"),
 (127, False, "Ue, como assim? Nao to entendendo nada"),
 (147, False, "Nao, nao e possivel. Vou ter que ir la agora"),
 (153, False, "Olha so isso! Pum!"),
 (159, False, "Nossa!"),
 (197, False, "sendo nerd e burro... nao e possivel"),
 (217, False, "Hacker lindinho? Ate voce?"),
 (250, False, "Barraban! E as duas foram embora"),
 (257, False, "Baniu elas? E claro que sim"),
]

def tc(f): return "00:%02d:%02d:%02d" % (f // 3600, (f // 60) % 60, f % 60)
plano = []; lin = []
for tipo, i, j, prm, txt in Z:
    f0, f1 = ini[i], fim[j]; dur = (f1 - f0) / 60
    if tipo == 'cam': ks = keys_cam(dur, prm); faixa = 'w'
    else:
        faixa = 'g'
        ks = {'leg': lambda: keys_suave(dur, prm), 'elem': lambda: keys_suave(dur, prm),
              'din': lambda: keys_dinheiro(dur), 'botao': lambda: keys_botao(dur, prm),
              'dest': lambda: keys_dest(dur, prm)}[tipo]()
    plano.append(dict(tipo=tipo, f0=f0, f1=f1, faixa=faixa, esconde=tipo in ('leg', 'elem', 'din', 'botao'), keys=ks))
    lin.append("%s %-5s %5.2fs  S %s->%s  %s" % (tc(f0), tipo, dur, ks[0][1], ks[-1][1], txt))
rap = []
for i, sh, txt in R:
    f0, f1 = ini[i], fim[i]; dur = (f1 - f0) / 60
    for z in plano:
        assert not (z['f0'] < f1 and f0 < z['f1'] and (z['esconde'] or z['tipo'] in ('cam', 'dest'))), (i, txt)
    rap.append(dict(f0=f0, f1=f1, shake=sh, keys=keys_rapido(dur)))
    lin.append("%s wcam  %5.2fs  53->59%s  %s" % (tc(f0), dur, " +shake" if sh else "", txt))
assert min(z['f0'] for z in plano) >= 4828
open(S + r"\plano_zooms2.js", "w", encoding="utf-8").write("var PLANO=" + json.dumps(plano) + ";var RAP=" + json.dumps(rap) + ";")
open(S + r"\plano_zooms2.txt", "w", encoding="utf-8").write("\n".join(sorted(lin)))
from collections import Counter
print(len(plano), "zooms", dict(Counter(p['tipo'] for p in plano)), "| webcam rapido", len(rap), "| keys max", max(len(p['keys']) for p in plano))
print("din 68:", plano[18]['keys'][0], plano[18]['keys'][28], plano[18]['keys'][-1])
print("suave:", plano[0]['keys'][0], plano[0]['keys'][-1])
print("rap:", rap[0]['keys'][0], rap[0]['keys'][11], rap[0]['keys'][-1])
