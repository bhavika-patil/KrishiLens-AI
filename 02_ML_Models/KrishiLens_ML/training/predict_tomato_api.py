
import sys
import json
import tensorflow as tf
import numpy as np

from PIL import Image
from pathlib import Path

MODEL_PATH = Path(r"D:\KrishiLens_ML\tomato_model.keras")

CLASS_NAMES = [
    'Tomato_Bacterial_spot',
    'Tomato_Early_blight',
    'Tomato_Late_blight',
    'Tomato_Leaf_Mold',
    'Tomato_Septoria_leaf_spot',
    'Tomato_Spider_mites_Two_spotted_spider_mite',
    'Tomato__Target_Spot',
    'Tomato__Tomato_YellowLeaf__Curl_Virus',
    'Tomato__Tomato_mosaic_virus',
    'Tomato_healthy'
]

# Load model
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

model = tf.keras.models.load_model(MODEL_PATH)


def predict(image_path):

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError("Uploaded image not found.")

    # Load and preprocess image
    image = Image.open(image_path).convert("RGB")
    image = image.resize((224, 224), Image.Resampling.NEAREST)

    array = np.array(image, dtype=np.float32)
    array = array / 255.0
    array = np.expand_dims(array, axis=0)

    # Model prediction
    predictions = model.predict(array, verbose=0)[0]

    if len(predictions) != len(CLASS_NAMES):
        raise ValueError("Model output and class names do not match.")

    index = int(np.argmax(predictions))

    # Debug information goes to stderr, not Django JSON output
    debug_results = {
        CLASS_NAMES[i]: round(float(predictions[i]) * 100, 2)
        for i in range(len(CLASS_NAMES))
    }

    print(
        "CLASS PROBABILITIES: " + json.dumps(debug_results),
        file=sys.stderr
    )

    return {
        "disease": CLASS_NAMES[index],
        "confidence": round(float(predictions[index]) * 100, 2)
    }


if __name__ == "__main__":

    try:
        if len(sys.argv) < 2:
            raise ValueError("Please provide an image path.")

        result = predict(sys.argv[1])
        print(json.dumps(result))

    except Exception as error:
        print(json.dumps({"error": str(error)}))
        sys.exit(1)
