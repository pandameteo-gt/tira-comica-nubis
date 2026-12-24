# Voces de "Nubis y el misterio de la gota perdida" (comic 4) con Chatterbox es-MX, local en la GPU.
# Mismo proceso que generar_libro_local.py (comic 1). Salida: G:\Nubis_Voz\gota\<id>_s<semilla>.wav
# Al terminar espera hasta 45 min por si hay frases que repetir (repetir_gota.json). Cerrar la ventana lo detiene.
import json, time, torch, torchaudio as ta
from pathlib import Path
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from chatterbox.models.s3gen import S3Gen
_orig = S3Gen.load_state_dict
S3Gen.load_state_dict = lambda self, sd, strict=True, **k: _orig(self, sd, strict=False, **k)
R = Path(r'G:\Nubis_Voz'); OUT = R / 'gota'; OUT.mkdir(exist_ok=True)
log = open(R / 'registro_gota.txt', 'a', encoding='utf-8')
def L(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s + '\n'); log.flush()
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
                w = m.generate(x['text'], language_id='es', audio_prompt_path=str(R / 'referencias' / f"{x['ref']}.wav"),
                               exaggeration=x['ex'], cfg_weight=x['cfg'], temperature=0.7)
                ta.save(str(f), w, m.sr); L('OK', x['id'], s, x['ref'])
            except Exception as e:
                L('ERROR', x['id'], s, repr(e))
    L('Listo', time.ctime())
pasada(json.load(open(R / 'lineas_gota.json', encoding='utf-8')))
rep = R / 'repetir_gota.json'; visto = 0; t0 = time.time()
while time.time() - t0 < 45 * 60:
    if rep.exists() and rep.stat().st_mtime != visto:
        time.sleep(2); visto = rep.stat().st_mtime
        d = json.load(open(rep, encoding='utf-8'))
        if not d: break
        pasada(d); t0 = time.time()
    time.sleep(3)
L('Fin', time.ctime())
