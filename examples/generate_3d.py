from omnigen.inference.generator import OmniGenerator
import numpy as np

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
mesh = gen.generate_3d(prompt="Stylized fantasy sword")
# mesh is expected to be a numpy array or compatible with trimesh/pytorch3d
np.save("generated_mesh.npy", mesh)
