from omnigen.inference.generator import OmniGenerator

from PIL import Image
import numpy as np

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
img = gen.generate_image(prompt="A futuristic city at sunset")
# img is expected to be a numpy array or PIL Image
if isinstance(img, np.ndarray):
    img = Image.fromarray(img)
img.save("generated_image.png")
