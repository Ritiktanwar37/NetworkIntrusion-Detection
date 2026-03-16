import sys
import os
from pathlib import Path

# Add project root to sys.path
root_path = Path(__file__).resolve().parents[1]
sys.path.append(str(root_path))

from src.pipelines.training_pipeline import TrainingPipeline
from src.core.logger import get_logger

logger = get_logger(__name__)

def main():
    try:
        pipeline = TrainingPipeline()
        pipeline.run()
        print("Training completed successfully!")
    except Exception as e:
        logger.error(f"Training failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
