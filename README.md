# OmniGen: Multi-Modal Generative AI

OmniGen is a state-of-the-art multi-modal generative AI system capable of generating text, images, video, audio, and 3D content. It features a unified transformer-based architecture, modular design, and GPU-optimized pipelines for research and production.

## Supported Modalities
- Text
- Images
- Video
- Audio
- 3D (point clouds/meshes)

## Installation
```bash
pip install -e .
```

## Training Example (Text → Image)
```bash
python scripts/train_image.py --config configs/default.yaml
```

## Example Generation
```python
from omnigen.inference.generator import OmniGenerator

gen = OmniGenerator(model_checkpoint="omnigen.ckpt")
img = gen.generate_image(prompt="A futuristic city at sunset")
audio = gen.generate_audio(prompt="Relaxing ocean waves")
video = gen.generate_video(prompt="Birds flying over mountains")
mesh = gen.generate_3d(prompt="Stylized fantasy sword")
text = gen.generate_text(prompt="Once upon a time in a magical kingdom")
```

## Contribution Guide
- Fork the repo and submit pull requests
- Follow PEP8 and add unit tests
- See [docs/getting_started.md](docs/getting_started.md) for more info

## License
MIT License (see LICENSE)
