# voz.py <carpeta de los mp4 mudos> <salida> [escenas] [voz]: pone la locución de guion.json a los vídeos de grabar.mjs, frase a frase en su segundo.
# Voz sintética, hecha aquí y sin coste: «davefx-medium» (Piper, español de España, datos CC0: se puede usar en un negocio). No es la voz de Pelayo.
# pip install piper-tts; el modelo, de github.com/k2-fsa/sherpa-onnx (tts-models). Descartadas: «miro-high» (licencia no comercial) y Supertonic 3 (sesea a ratos).
# Si prefiere grabarla él: el mismo guion, una pista por vídeo, y se junta con ffmpeg -c:v copy.
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
AQ = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(AQ + '/guion.json', encoding='utf-8')); M = os.environ.get('MODELOS', '/home/claude/trabajo/voz')
def motor(v):
    k, _, n = v.partition(':')
    if k == 'super':
        import sherpa_onnx
        d = M + '/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; m = sherpa_onnx.OfflineTtsModelConfig(num_threads=2)
        m.supertonic = sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=d + 'duration_predictor.int8.onnx', text_encoder=d + 'text_encoder.int8.onnx', vector_estimator=d + 'vector_estimator.int8.onnx', vocoder=d + 'vocoder.int8.onnx', tts_json=d + 'tts.json', unicode_indexer=d + 'unicode_indexer.bin', voice_style=d + 'voice.bin')
        t = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=m))
        def di(x, vel=1.0):
            c = sherpa_onnx.GenerationConfig(); c.sid = int(n or 0); c.speed = vel; c.silence_scale = .25; c.extra = {'lang': 'es'}; c.num_steps = 12
            a = t.generate(x, c); return limpia(np.asarray(a.samples, dtype=np.float32), a.sample_rate)
    else:
        from piper_tts import PiperVoice, SynthesisConfig
        t = PiperVoice.load(M + f'/vits-piper-es_ES-{k}/es_ES-{k}.onnx')
        def di(x, vel=1.0):
            c = list(t.synthesize(x, SynthesisConfig(length_scale=1.06 / vel, noise_scale=.6, noise_w_scale=.7))); y = []
            for i, q in enumerate(c): y += ([np.zeros(int(.22 * q.sample_rate), np.float32)] if i else []) + [limpia(q.audio_float_array.astype(np.float32), q.sample_rate)[0]]
            return np.concatenate(y), c[0].sample_rate
    return di
def limpia(y, sr):  # sin silencios en las puntas y con un fundido muy corto
    i = np.where(np.abs(y) > .012)[0]; y = y[max(0, i[0] - int(.012 * sr)):i[-1] + int(.05 * sr)].copy(); f = int(.008 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y, sr
def oreja():  # reconocedor opcional: de varias tomas se queda la que mejor se entiende
    d = M + '/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'
    if not os.path.exists(d): return None
    import sherpa_onnx, re, unicodedata; from num2words import num2words; from difflib import SequenceMatcher
    r = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d + '/encoder.int8.onnx', decoder=d + '/decoder.int8.onnx', joiner=d + '/joiner.int8.onnx', tokens=d + '/tokens.txt', num_threads=2, model_type='nemo_transducer')
    def llano(x):
        x = re.sub(r'(\d)\.(\d{3})', r'\1\2', x).replace('%', ' por ciento'); x = re.sub(r'(\d+),(\d+)', lambda m: num2words(int(m[1]), lang='es') + ' coma ' + num2words(int(m[2]), lang='es'), x); x = re.sub(r'\d+', lambda m: num2words(int(m[0]), lang='es'), x)
        return re.sub(r'[^a-z ]+', ' ', unicodedata.normalize('NFD', x.lower()).encode('ascii', 'ignore').decode()).replace('veintiun ', 'veintiuno ').split()
    def nota(y, sr, x):
        q = np.zeros(int(.4 * sr), np.float32); c = r.create_stream(); c.accept_waveform(sr, np.concatenate([q, y, q])); r.decode_stream(c); return SequenceMatcher(None, ' '.join(llano(x)), ' '.join(llano(c.result.text))).ratio(), c.result.text
    return nota
def pista(di, L, dur, vel, nota=None, tomas=6):
    sr = None; P = None; av = []
    for i, (t0, x) in enumerate(L):
        fin = (L[i + 1][0] if i + 1 < len(L) else dur - .15) - .12; h = fin - t0; mejor = None
        for k in range(tomas if nota else 1):
            y, sr = di(x, vel)
            if len(y) / sr > h: y, sr = di(x, vel * min(1.22, len(y) / sr / h + .02))
            n, oido = nota(y, sr, x) if nota else (1, x); n -= .3 * max(0, len(y) / sr - h)
            if mejor is None or n > mejor[0]: mejor = (n, y, oido)
            if n > .985: break
        n, y, oido = mejor
        if len(y) / sr > h + .03: av.append(f'«{x[:28]}…» se pasa {len(y) / sr - h:.1f} s')
        if n < .93: av.append(f'«{x}» se oye «{oido}» ({n:.2f})')
        if P is None: P = np.zeros(int(dur * sr) + sr, np.float32)
        a = int(t0 * sr); P[a:a + len(y)] += y * (.12 / max(1e-3, float(np.sqrt((y ** 2).mean()))))
    return P[:int(dur * sr)], sr, av
if __name__ == '__main__':
    ent, sal = sys.argv[1:3]; ids = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'todas' else list(G); v = sys.argv[4] if len(sys.argv) > 4 else 'davefx-medium'; vel = float(os.environ.get('VEL', '1')); di = motor(v); nota = oreja(); os.makedirs(sal, exist_ok=True)
    de = None
    for i in ids:
        for fm in ('vertical', 'horizontal'):
            f = f'{ent}/fbe-{i}-{fm}.mp4'
            if not os.path.exists(f): continue
            dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
            if i != de: de = i; P, sr, av = pista(di, G[i], dur, vel, nota); print(i, *(av or ['ok']))
            w = tempfile.mktemp('.wav'); sf.write(w, P, sr)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', f'{sal}/fbe-{i}-{fm}-voz.mp4'], check=True); os.remove(w)
