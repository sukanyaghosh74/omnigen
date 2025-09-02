import argparse
from omnigen.core.model import OmniGenModel
from omnigen.data.text_loader import TextLoader
from omnigen.training.trainer import Trainer
from omnigen.training.scheduler import get_scheduler

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, required=True)
    args = parser.parse_args()
    # TODO: Load config
    # TODO: Initialize model, data, optimizer, scheduler
    # TODO: Train model
