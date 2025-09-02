from omnigen.inference.generator import OmniGenerator
import soundfile as sf

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
audio = gen.generate_audio(prompt="Relaxing ocean waves")
# audio is expected to be a numpy array
sf.write("generated_audio.wav", audio, 16000)
