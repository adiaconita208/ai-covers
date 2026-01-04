from gradio_client import Client, file

client = Client("r3gm/rvc_zero")
result = client.predict(
		audio_files=[file("harvard_5sec.wav")],
		file_m=file("michael_jackson.pth"),
		pitch_alg="rmvpe+",
		pitch_lvl=0,
		file_index=file("michael_jackson.pth"),
		index_inf=0.75,
		r_m_f=3,
		e_r=0.25,
		c_b_p=0.5,
		active_noise_reduce=False,
		audio_effects=False,
		api_name="/run"
)
print(result)

import shutil
import os

# Extrage fișierul generat din listă
output_path = result[0]
# Numele fișierului final (doar numele, fără calea completă)
filename = os.path.basename(output_path)
# Calea unde vrei să îl salvezi (același director ca scriptul)
destination = os.path.join(os.path.dirname(__file__), filename)

# Copiază fișierul
shutil.copy(output_path, destination)
print(f"Fișierul a fost salvat în: {destination}")