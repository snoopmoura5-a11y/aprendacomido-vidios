"""vid.py t|i lista : foto -> video (LTX destilado)"""
import sys,json,time,os,torch,numpy as np,subprocess
J=[json.loads(l) for l in open(sys.argv[2]) if l.strip()];torch.set_num_threads(4)
if sys.argv[1]=='t':
    import openvino as ov;from transformers import AutoTokenizer
    T=AutoTokenizer.from_pretrained('t5/tokenizer_2');B=ov.Core().compile_model('t5/text_encoder_2/openvino_model.xml','CPU')
    for j in J: q=T([j['p']],padding='max_length',max_length=128,truncation=True,return_tensors='np');np.savez(f"emb/v_{j['n']}.npz",e=B(q['input_ids'])[0],m=q['attention_mask'])
    print('ok')
else:
    from diffusers import LTXImageToVideoPipeline,LTXVideoTransformer3DModel,AutoencoderKLLTXVideo,FlowMatchEulerDiscreteScheduler
    from PIL import Image
    f='ltx/ltxv-2b-0.9.8-distilled.safetensors';c='ltx/cfg';d=torch.bfloat16
    import diffusers.pipelines.ltx.pipeline_ltx_image2video as pl
    SG=[1.,.9937,.9875,.9812,.975,.9094,.725]
    def rt(sch,n=None,device=None,timesteps=None,sigmas=None,**k): sch.set_timesteps(sigmas=SG,device=device,mu=0.); return sch.timesteps,len(sch.timesteps)
    pl.retrieve_timesteps=rt
    P=LTXImageToVideoPipeline(FlowMatchEulerDiscreteScheduler(use_dynamic_shifting=False,shift=1.),AutoencoderKLLTXVideo.from_single_file(f,config=c+'/vae',torch_dtype=d),None,None,LTXVideoTransformer3DModel.from_single_file(f,config=c+'/transformer',torch_dtype=d));P.set_progress_bar_config(mininterval=5)
    P.vae.enable_tiling()
    for j in J:
        for s in j['s']:
            o=f"{j['n']}-{s}.mp4"
            if os.path.exists(o): continue
            t=time.time();z=np.load(f"emb/v_{j['n']}.npz");im=Image.open(j['i']).convert('RGB');w,h=j['w'],j['h'];k=max(w/im.width,h/im.height);im=im.resize((round(im.width*k),round(im.height*k)),3);x,y=(im.width-w)//2,(im.height-h)//2;im=im.crop((x,y,x+w,y+h))
            v=P(image=im,prompt_embeds=torch.from_numpy(z['e']).to(d),prompt_attention_mask=torch.from_numpy(z['m']),width=w,height=h,num_frames=j['f'],frame_rate=24,num_inference_steps=7,guidance_scale=1.,decode_timestep=.05,decode_noise_scale=.025,generator=torch.Generator().manual_seed(s),output_type='np').frames[0]
            p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {w}x{h} -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p {o}",shell=True,stdin=subprocess.PIPE);p.stdin.write((v.clip(0,1)*255).astype('uint8').tobytes());p.stdin.close();p.wait();print('VIDEO',o,round(time.time()-t),flush=True)
