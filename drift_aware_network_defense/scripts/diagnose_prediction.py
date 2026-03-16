import sys
from pathlib import Path

# Add project root to sys.path
root_path = Path(__file__).resolve().parents[1]
sys.path.append(str(root_path))

from src.data.url_extractor import URLFeatureExtractor
from src.api.services.model_loader import ModelLoader
import pandas as pd

def test_url(url):
    print(f"\n--- Testing URL: {url} ---")
    extractor = URLFeatureExtractor()
    features = extractor.extract_features(url)
    print("Extracted Features (Preview):")
    print(features.to_dict(orient='records')[0])
    
    loader = ModelLoader()
    model = loader.load_latest_model(stage="Staging")
    
    # Check if model expects scaled data
    # In training_pipeline, we used DataTransformer(target_column="Result")
    # which uses StandardScaler on numerical columns.
    
    pred = model.predict(features)
    print(f"Prediction: {pred[0]}")
    
    try:
        probs = model.predict_proba(features)
        print(f"Probabilities: {probs[0]}")
    except:
        print("Probabilities not available")

if __name__ == "__main__":
    test_url("https://www.python.org")
    test_url("http://suspicious-malware-link.top/login")
