"""cam.py t|i lista : etapa texto / etapa imagem (bf16 + AMX)"""
import sys,json,time,os,torch,gc
J=[json.loads(l) for l in open(sys.argv[2]) if l.strip()];os.makedirs('emb',exist_ok=True);torch.set_num_threads(4)
from diffusers import ZImagePipeline,ZImageTransformer2DModel,AutoencoderKL,GGUFQuantizationConfig,FlowMatchEulerDiscreteScheduler
from transformers import AutoTokenizer,AutoModel
S=FlowMatchEulerDiscreteScheduler.from_pretrained('zt/scheduler')
if sys.argv[1]=='t':
    P=ZImagePipeline(S,None,AutoModel.from_pretrained('zt/text_encoder',dtype=torch.bfloat16),AutoTokenizer.from_pretrained('zt/tokenizer'),None)
    for j in J:
        with torch.inference_mode(): e=P.encode_prompt(j['p'],device='cpu',do_classifier_free_guidance=False)[0]
        torch.save(e,f"emb/{j['n']}.pt")
    print('textos ok')
else:
    from diffusers.loaders import single_file_model as sf
    d=sf.SINGLE_FILE_LOADABLE_CLASSES['ZImageTransformer2DModel'];g0=d['checkpoint_mapping_fn']
    def g1(checkpoint,**k):
        r=g0(checkpoint,**k)
        for q in ('x_pad_token','cap_pad_token'):
            if q in r and r[q].ndim==1: r[q]=r[q].unsqueeze(0)
        return r
    d['checkpoint_mapping_fn']=g1
    t=time.time();T=ZImageTransformer2DModel.from_single_file('zi/z_image_turbo-Q8_0.gguf',config='zt/transformer',quantization_config=GGUFQuantizationConfig(compute_dtype=torch.bfloat16),torch_dtype=torch.bfloat16)
    V=AutoencoderKL.from_pretrained('zt/vae',torch_dtype=torch.bfloat16);P=ZImagePipeline(S,V,None,None,T);P.set_progress_bar_config(mininterval=5);print('carregou',round(time.time()-t),flush=True)
    for j in J:
        for s in j['s']:
            f=f"{j['n']}-{s}.png"
            if os.path.exists(f): continue
            t=time.time();im=P(prompt_embeds=torch.load(f"emb/{j['n']}.pt"),width=j['w'],height=j['h'],num_inference_steps=j.get('k',9),guidance_scale=0.,generator=torch.Generator().manual_seed(s)).images[0];im.save(f);print('FOTO',f,round(time.time()-t),flush=True)
