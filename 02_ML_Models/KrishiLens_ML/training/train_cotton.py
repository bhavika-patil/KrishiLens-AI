import tensorflow as tf
import numpy as np

from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from pathlib import Path

DATASET_PATH = Path(
    r"C:\Users\patil\OneDrive\Desktop\Mini Project\KrishiLens_Backend\dataset\cotton\Cotton_Original_Dataset"
)

MODEL_PATH = Path(r"D:\KrishiLens_ML\cotton_model.keras")

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 20
SEED = 42

train_datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True
)

val_datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2
)

train_data = train_datagen.flow_from_directory(
    str(DATASET_PATH),
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    seed=SEED
)

val_data = val_datagen.flow_from_directory(
    str(DATASET_PATH),
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    seed=SEED,
    shuffle=False
)

print("\nCLASS MAPPING:")
print(train_data.class_indices)

class_counts = np.bincount(train_data.classes)
total_samples = len(train_data.classes)
num_classes = len(class_counts)

class_weights = {
    i: total_samples / (num_classes * count)
    for i, count in enumerate(class_counts)
}

model = models.Sequential([
    layers.Input(shape=(224, 224, 3)),
    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),
    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),
    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),
    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.5),
    layers.Dense(num_classes, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

callbacks = [
    EarlyStopping(
        monitor="val_loss",
        patience=4,
        restore_best_weights=True
    ),
    ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2,
        min_lr=0.00001
    )
]

model.fit(
    train_data,
    validation_data=val_data,
    epochs=EPOCHS,
    class_weight=class_weights,
    callbacks=callbacks
)

loss, accuracy = model.evaluate(val_data)

print("\nFINAL VALIDATION RESULTS")
print("Validation Loss:", loss)
print("Validation Accuracy:", accuracy * 100, "%")

model.save(MODEL_PATH)

print("\nModel saved successfully:", MODEL_PATH)
print("Cotton training completed!")
