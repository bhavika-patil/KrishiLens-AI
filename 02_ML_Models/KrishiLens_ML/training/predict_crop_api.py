import sys
import json
import tensorflow as tf
import numpy as np

from PIL import Image
from pathlib import Path

BASE_PATH = Path(r"D:\KrishiLens_AI\02_ML_Models\KrishiLens_ML")

CROP_MODELS = {
    "tomato": {
        "model": BASE_PATH / "tomato_model.keras",
        "classes": [
            "Tomato_Bacterial_spot",
            "Tomato_Early_blight",
            "Tomato_Late_blight",
            "Tomato_Leaf_Mold",
            "Tomato_Septoria_leaf_spot",
            "Tomato_Spider_mites_Two_spotted_spider_mite",
            "Tomato__Target_Spot",
            "Tomato__Tomato_YellowLeaf__Curl_Virus",
            "Tomato__Tomato_mosaic_virus",
            "Tomato_healthy"
        ]
    },
    "potato": {
        "model": BASE_PATH / "potato_model.keras",
        "classes": [
            "Potato___Early_blight",
            "Potato___Late_blight",
            "Potato___healthy"
        ]
    },
    "banana": {
        "model": BASE_PATH / "banana_model.keras",
        "classes": [
            "Anthracnose",
            "Banana Skipper Damage",
            "Black and Yellow Sigatoka",
            "Chewing insect damage on banana leaf",
            "Healthy Banana  leaf",
            "Panama Wilt Disease"
        ]
    },
    "cotton": {
        "model": BASE_PATH / "cotton_model.keras",
        "classes": [
            "Alternaria Leaf Spot",
            "Bacterial Blight",
            "Fusarium Wilt",
            "Healthy Leaf",
            "Verticillium Wilt"
        ]
    }
}


def predict(crop_name, image_path):

    crop_name = crop_name.lower()

    if crop_name not in CROP_MODELS:
        raise ValueError("Unsupported crop selected.")

    config = CROP_MODELS[crop_name]
    model_path = config["model"]
    class_names = config["classes"]

    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError("Uploaded image not found.")

    model = tf.keras.models.load_model(model_path)

    image = Image.open(image_path).convert("RGB")
    image = image.resize((224, 224), Image.Resampling.NEAREST)

    array = np.array(image, dtype=np.float32) / 255.0
    array = np.expand_dims(array, axis=0)

    predictions = model.predict(array, verbose=0)[0]

    if len(predictions) != len(class_names):
        raise ValueError("Model output and class names do not match.")

    index = int(np.argmax(predictions))

    return {
        "disease": class_names[index],
        "confidence": round(float(predictions[index]) * 100, 2)
    }


if __name__ == "__main__":
    try:
        if len(sys.argv) < 3:
            raise ValueError("Usage: predict_crop_api.py crop_name image_path")

        result = predict(sys.argv[1], sys.argv[2])
        print(json.dumps(result))

    except Exception as error:
        print(json.dumps({"error": str(error)}))
        sys.exit(1)

