import sys,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
T=open('scripts/test-remy-original.txt',encoding='utf-8').read().strip()
V={'qwen_a':"A French man in his forties, native Parisian French accent, warm deep natural voice, a storyteller telling a true story quietly to a friend at night, close to the microphone, calm, sincere, conversational, natural breathing and pauses, restrained emotion. Not an announcer.",
'qwen_b':"A native French young man around thirty, natural everyday voice, slightly husky, telling a moving story simply, intimate and gentle, varied intonation, natural hesitations and pauses, melancholic then hopeful at the end."}
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
k=sys.argv[1];torch.manual_seed(7);t=time.time()
w,sr=m.generate_voice_design(text=T,language="French",instruct=V[k]);sf.write(f'test_voix/{k}.wav',w[0],sr);print(k,len(w[0])/sr,'s audio en',time.time()-t)
