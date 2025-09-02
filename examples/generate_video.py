from omnigen.inference.generator import OmniGenerator
import imageio
import numpy as np

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
video = gen.generate_video(prompt="Birds flying over mountains")
# video is expected to be a numpy array of shape (num_frames, H, W, C)
imageio.mimsave("generated_video.gif", video, fps=8)
