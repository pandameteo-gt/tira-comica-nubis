# Voces de "Nubis y el abrigo de Nochebuena" con Chatterbox es-MX, local en la GPU.
# Mismo proceso que generar_libro_local.py (comic 1). Salida: carpeta tomas, junto a este archivo. G:\Nubis_Voz solo se lee.
# Al terminar deja audios_nochebuena.zip junto a este archivo.
import json, time, torch, torchaudio as ta
from pathlib import Path
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from chatterbox.models.s3gen import S3Gen
_orig = S3Gen.load_state_dict
S3Gen.load_state_dict = lambda self, sd, strict=True, **k: _orig(self, sd, strict=False, **k)
R = Path(r'G:\Nubis_Voz'); OUT = Path(__file__).resolve().parent / 'tomas'; OUT.mkdir(exist_ok=True)
log = open(Path(__file__).resolve().parent / 'registro_nochebuena.txt', 'a', encoding='utf-8')
def L(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s + '\n'); log.flush()
AQUI = Path(__file__).resolve().parent
REFS = [Path.home() / 'Desktop' / 'NUBIS' / 'Voz_Local' / 'referencias', R / 'referencias']
def ref(n):  # la nina usa gotita2 (voz suave); si no existe, gotita
    for q in (['gotita2', 'gotita'] if n == 'gotita' else [n]):
        for d in REFS:
            if (d / f'{q}.wav').exists(): return str(d / f'{q}.wav')
    raise FileNotFoundError(f'No encuentro la voz de referencia {n}.wav en ' + ' ni en '.join(map(str, REFS)))
for _n in ('narrador','nubis','cientifica','tecnico','gotita'): L('Voz', _n, ref(_n))
L('Cargando', time.ctime(), 'CUDA', torch.cuda.is_available())
ck = R / 'modelos' / 'cb_es_mx'
t3 = next(p.name for p in ck.glob('t3_*.safetensors'))
m = ChatterboxMultilingualTTS.from_local(ck, 'cuda', t3_model=t3)
def pasada(lines):
    L('Inicio', time.ctime(), sum(len(x['seeds']) for x in lines), 'tomas')
    for x in lines:
        for s in x['seeds']:
            f = OUT / f"{x['id']}_s{s}.wav"
            if f.exists(): continue
            try:
                torch.manual_seed(s)
                w = m.generate(x['text'], language_id='es', audio_prompt_path=ref(x['ref']),
                               exaggeration=x['ex'], cfg_weight=x['cfg'], temperature=0.7)
                ta.save(str(f), w, m.sr); L('OK', x['id'], s, x['ref'])
            except Exception as e:
                L('ERROR', x['id'], s, repr(e))
    L('Listo', time.ctime())
pasada(json.load(open(AQUI / 'lineas_nochebuena.json', encoding='utf-8')))

# Elige la mejor toma de cada frase, recorta silencios, iguala el volumen y arma audios_nochebuena.zip
def preparar(lineas):
    import numpy as np, soundfile as sf, zipfile
    base = Path(__file__).resolve().parent; L2 = OUT.parent / 'elegidas'; L2.mkdir(exist_ok=True); faltan = []; hechos = []
    for x in lineas:
        tomas = []
        for s in x['seeds']:
            f = OUT / f"{x['id']}_s{s}.wav"
            if not f.exists(): continue
            a, sr = sf.read(str(f), dtype='float32')
            if a.ndim > 1: a = a.mean(1)
            n = max(1, int(sr * .02)); e = np.array([np.sqrt((a[k:k+n]**2).mean()) for k in range(0, len(a), n)])
            if not len(e) or e.max() < 1e-3: continue
            v = np.where(e > e.max() * .03)[0]; a = a[max(0, v[0]*n - int(sr*.06)):(v[-1]+1)*n + int(sr*.18)]
            tomas.append((abs(len(a)/sr - len(x['text'])/15.0), s, a, sr))   # unas 15 letras por segundo
        if not tomas: faltan.append(x['id']); continue
        _, s, a, sr = min(tomas, key=lambda t: t[:2])
        act = a[np.abs(a) > np.abs(a).max() * .05]; g = .11 / max(1e-4, float(np.sqrt((act**2).mean())))
        a = a * min(g, .94 / float(np.abs(a).max())); m = int(sr * .012); a[:m] *= np.linspace(0, 1, m); a[-m:] *= np.linspace(1, 0, m)
        d = L2 / f"{x['id']}.wav"; sf.write(str(d), a, sr); hechos.append(d); L('Elegida', x['id'], 'toma', s, round(len(a)/sr, 1), 's')
    z = base / 'audios_nochebuena.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as q:
        for d in hechos: q.write(d, d.name)
    L('LISTO:', len(hechos), 'de', len(lineas), 'frases en', z)
    if faltan: L('FALTAN:', ' '.join(faltan))
preparar(json.load(open(AQUI / 'lineas_nochebuena.json', encoding='utf-8')))
L('Fin', time.ctime())
