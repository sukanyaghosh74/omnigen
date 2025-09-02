from omnigen.inference.generator import OmniGenerator

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
text = gen.generate_text(prompt="Once upon a time in a magical kingdom")
print(text)
