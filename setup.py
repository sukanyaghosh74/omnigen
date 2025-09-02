from setuptools import setup, find_packages

setup(
    name="omnigen",
    version="0.1.0",
    description="OmniGen: Multi-Modal Generative AI",
    author="OmniGen Contributors",
    packages=find_packages(where="python"),
    package_dir={"": "python"},
    install_requires=[
        "torch>=2.0.0",
        "torchvision",
        "torchaudio",
        "pytorch3d",
        "transformers",
        "datasets",
        "numpy",
        "scipy",
        "PyYAML"
    ],
    python_requires=">=3.8",
)
