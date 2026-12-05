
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

model = tf.keras.models.load_model(MODEL_PATH)


def predict_tomato(image_path):
    image = Image.open(image_path).convert("RGB")
    image = image.resize((224, 224))

    image_array = np.array(image, dtype=np.float32) / 255.0
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array, verbose=0)

    class_index = int(np.argmax(predictions[0]))
    confidence = float(predictions[0][class_index]) * 100

    return CLASS_NAMES[class_index], confidence


if __name__ == "__main__":

    dataset_path = Path(
        r"C:\Users\patil\OneDrive\Desktop\Mini Project\KrishiLens_Backend\dataset\tomato"
    )

    sample_image = next(
        (
            p for ext in ("*.jpg", "*.jpeg", "*.png")
            for p in dataset_path.rglob(ext)
        ),
        None
    )

    if sample_image:
        disease, confidence = predict_tomato(sample_image)

        print("Image:", sample_image.name)
        print("Predicted Disease:", disease)
        print(f"Confidence: {confidence:.2f}%")
    else:
        print("No sample image found!")
