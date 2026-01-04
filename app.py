import gradio as gr
from gradio_client import Client, file
import shutil
import os

client = Client("r3gm/rvc_zero")

# Load model choices from 'models' directory
MODEL_DIR = "models"

def get_model_choices():
    choices = []
    for name in os.listdir(MODEL_DIR):
        if name.endswith(".pth"):
            base = os.path.splitext(name)[0]
            index_path = os.path.join(MODEL_DIR, f"{base}.index")
            if os.path.exists(index_path):
                choices.append((base, base))
    return choices

model_choices = get_model_choices()

def convert(audio, model_name, pitch):
    model_path = os.path.join(MODEL_DIR, f"{model_name}.pth")
    index_path = os.path.join(MODEL_DIR, f"{model_name}.index")
    
    result = client.predict(
        audio_files=[file(audio)],
        file_m=file(model_path),
        pitch_alg="rmvpe+",
        pitch_lvl=pitch,
        file_index=file(index_path),
        index_inf=0.75,
        r_m_f=3,
        e_r=0.25,
        c_b_p=0.5,
        active_noise_reduce=False,
        audio_effects=False,
        api_name="/run"
    )

    output_path = result[0]
    filename = os.path.basename(output_path)
    destination = os.path.join(os.path.dirname(__file__), filename)
    shutil.copy(output_path, destination)

    return destination

def refresh_models():
    dropdown.choices = get_model_choices()
    return gr.update(choices=dropdown.choices)

ui = gr.Blocks(css="""
    #title, #subtitle {
        text-align: center;
        display: block;
    }
""")

with ui:
    gr.Markdown("# AICovers", elem_id="title")
    gr.Markdown("Transformă-ți vocea într-o legendă cu un singur click!", elem_id="subtitle")
    audio_input = gr.Audio(type="filepath", label="Input or Record Audio", interactive=True)
    dropdown = gr.Dropdown(choices=model_choices, label="Select Voice Model")
    pitch_slider = gr.Slider(minimum=-12, maximum=12, step=1, value=0, label="Pitch Level")
    output_audio = gr.Audio(label="Converted Voice Output")
    refresh_button = gr.Button("Refresh Models")

    refresh_button.click(fn=refresh_models, inputs=[], outputs=[dropdown])
    convert_button = gr.Button("Convert")

    convert_button.click(fn=convert, inputs=[audio_input, dropdown, pitch_slider], outputs=output_audio)

ui.launch()