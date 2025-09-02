# Getting Started with OmniGen

## Installation

Clone the repo and install in editable mode:
```bash
git clone https://github.com/your-org/omnigen.git
cd omnigen
pip install -e .
```

## Dataset Setup

Each data loader will automatically download a small sample dataset for testing. For custom datasets, see the respective loader docs in `python/omnigen/data/`.

## Training

Train a modality-specific or multi-modal model:
```bash
python scripts/train_text.py --config configs/default.yaml
python scripts/train_image.py --config configs/default.yaml
python scripts/train_audio.py --config configs/default.yaml
python scripts/train_video.py --config configs/default.yaml
python scripts/train_3d.py --config configs/default.yaml
```

## Multi-Modal Inference

```python
from omnigen.inference.generator import OmniGenerator

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
img = gen.generate_image(prompt="A futuristic city at sunset")
audio = gen.generate_audio(prompt="Relaxing ocean waves")
video = gen.generate_video(prompt="Birds flying over mountains")
mesh = gen.generate_3d(prompt="Stylized fantasy sword")
text = gen.generate_text(prompt="Once upon a time in a magical kingdom")
```

## More Info
- See [README.md](../README.md) for project overview
- See `python/omnigen/` for codebase structure
- Contributions welcome!
