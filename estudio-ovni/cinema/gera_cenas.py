# Gera as cenas estilo cinema com SDXL-Turbo (CPU) e corrige rostos (recorta cada rosto, refaz em alta e cola de volta).
# Uso: python3 gera_cenas.py cenas.json   -> cada item: {"out": caminho, "prompt": texto, "seed": n, "rosto": true/false}
import sys, json, os, torch, numpy as np, cv2
from PIL import Image, ImageFilter
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
torch.set_num_threads(4)
EST = ', cinematic photorealistic film still, shot on 35mm, high-budget movie, detailed realistic skin texture, natural proportions, volumetric light, shallow depth of field, cinematic color grading, sharp focus'
t2i = AutoPipelineForText2Image.from_pretrained('stabilityai/sdxl-turbo', torch_dtype=torch.bfloat16, variant='fp16'); t2i.vae.enable_tiling()
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def conserta_rostos(im, prompt, seed):
    a = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2GRAY)
    fs = casc.detectMultiScale(a, 1.08, 5, minSize=(28, 28))
    for (x, y, w, h) in fs:
        m = int(max(w, h) * 0.55); x0, y0 = max(0, x - m), max(0, y - m); x1, y1 = min(im.width, x + w + m), min(im.height, y + h + m)
        cr = im.crop((x0, y0, x1, y1)).resize((512, 512), Image.LANCZOS)
        g = torch.Generator().manual_seed(seed)
        novo = i2i(prompt='close-up portrait, beautiful detailed realistic face of an adult, symmetrical eyes, natural skin' + EST, image=cr,
                   strength=0.45, num_inference_steps=4, guidance_scale=0.0, generator=g).images[0]
        novo = novo.resize((x1 - x0, y1 - y0), Image.LANCZOS)
        mk = Image.new('L', novo.size, 0); b = int(min(novo.size) * 0.12)
        mk.paste(255, (b, b, novo.width - b, novo.height - b)); mk = mk.filter(ImageFilter.GaussianBlur(b * 0.7))
        im.paste(novo, (x0, y0), mk)
    print('rostos', len(fs), flush=True)
    return im

for c in json.load(open(sys.argv[1])):
    if os.path.exists(c['out']): print('JA', c['out'], flush=True); continue
    g = torch.Generator().manual_seed(c.get('seed', 7))
    im = t2i(prompt=c['prompt'] + EST, num_inference_steps=4, guidance_scale=0.0, width=576, height=1024, generator=g).images[0]
    if c.get('rosto'): im = conserta_rostos(im, c['prompt'], c.get('seed', 7))
    im.save(c['out']); print('OK', c['out'], flush=True)
