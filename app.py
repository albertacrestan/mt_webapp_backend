import gradio as gr
import io
import numpy as np
from PIL import Image
import SimpleITK as sitk

def process_image(pil_img, mode):
    # convert updated PIL image -> numpy array -> SimpleITK image
    arr = np.array(pil_img.convert("L"))
    sitk_img = sitk.GetImageFromArray(arr.astype(np.uint8))
    # apply filter based on chosen mode::
    if mode.lower() == "arteriosa":
        out = sitk.AdaptiveHistogramEqualization(sitk_img, alpha=0.4, beta=0.4) # increase contrast
    elif mode.lower() == "venosa":
        out = sitk.SmoothingRecursiveGaussian(sitk_img, sigma=0.5) # Gaussian smoothing
    out8 = sitk.Cast(sitk.RescaleIntensity(out, 0, 255), sitk.sitkUInt8) # rescale to 0-255 and convert to uint8 (for jpeg/png compatibility)
    out_arr = sitk.GetArrayFromImage(out8) # SimpleITK image -> numpy array
    out_pil = Image.fromarray(out_arr)  # numpy array -> PIL image
    return out_pil

# Gradio UI (define frontend interface)
with gr.Blocks() as demo:
    inp = gr.Image(type="pil", label="Input image") # upload input image (PIL format)
    mode = gr.Radio(["Arteriosa", "Venosa"], value="Arteriosa", label="Mode") # select processing mode
    btn = gr.Button("Process") # button to trigger processing
    out = gr.Image(label="Processed") # display processed image
    btn.click(fn=process_image, inputs=[inp, mode], outputs=out) # link button to processing function

# launch the app
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, ssr_mode=False, share=True)