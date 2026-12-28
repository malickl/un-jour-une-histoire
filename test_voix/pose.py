import sys,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
T=open('test_voix/texte_pose.txt',encoding='utf-8').read().strip()
B="Native French male speaker from Paris, no foreign accent. "
V={'a':B+"Man around forty with a low, warm, soft voice. Slow and unhurried speaking rate, every word clearly articulated and gently drawn out, steady even rhythm from start to finish. Phrases flow smoothly into each other with only short natural pauses. Very calm, composed, serene, tender. Bedtime storyteller speaking quietly, close to the microphone. Low energy, soft falling intonation at the end of sentences.",
'b':B+"Mature man around fifty, deep velvety chest voice, narrator of a melancholic short film. Speaks slowly and evenly, at a constant relaxed pace, never rushing any word, legato delivery, brief breaths between sentences. Quiet, grave, restrained emotion, understated. No excitement, no emphasis, no advertising tone.",
'c':B+"Man in his thirties, gentle low natural voice, confiding a childhood memory in a quiet room at night. Slow tempo, relaxed, words flowing calmly and regularly, soft breathy timbre, subtle nostalgia, small natural variations of pitch. Peaceful, intimate, sincere, almost whispering but still voiced."}
k,s=sys.argv[1].split('_')[1];torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
torch.manual_seed(int(s)*11);t=time.time()
w,sr=m.generate_voice_design(text=T,language="French",instruct=V[k],temperature=.8);sf.write(f'test_voix/pose_{k}{s}.wav',w[0],sr);print(len(w[0])/sr,'s audio en',time.time()-t)
