import json
import subprocess

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import PredictionForm, FeedbackForm
from .models import Prediction, Disease


ML_PYTHON = r"D:\KrishiLens_ML\env\python.exe"
ML_SCRIPT = r"D:\KrishiLens_AI\02_ML_Models\KrishiLens_ML\training\predict_crop_api.py"


DISEASE_MAPPING = {
    "tomato": {
        "Tomato_Bacterial_spot": "Bacterial Spot",
        "Tomato_Early_blight": "Early Blight",
        "Tomato_Late_blight": "Late Blight",
        "Tomato_Leaf_Mold": "Leaf Mold",
        "Tomato_Septoria_leaf_spot": "Septoria Leaf Spot",
        "Tomato_Spider_mites_Two_spotted_spider_mite": "Spider Mites",
        "Tomato__Target_Spot": "Target Spot",
        "Tomato__Tomato_YellowLeaf__Curl_Virus": "Tomato Yellow Leaf Curl Virus",
        "Tomato__Tomato_mosaic_virus": "Tomato Mosaic Virus",
        "Tomato_healthy": "Healthy",
    },

    "potato": {
        "Potato___Early_blight": "Early Blight",
        "Potato___Late_blight": "Late Blight",
        "Potato___healthy": "Healthy",
    },

    "banana": {
        "Anthracnose": "Anthracnose",
        "Banana Skipper Damage": "Banana Skipper Damage",
        "Black and Yellow Sigatoka": "Black and Yellow Sigatoka",
        "Chewing insect damage on banana leaf": "Chewing Insect Damage on Banana Leaf",
        "Healthy Banana  leaf": "Healthy",
        "Panama Wilt Disease": "Panama Wilt Disease",
    },

    "cotton": {
        "Alternaria Leaf Spot": "Alternaria Leaf Spot",
        "Bacterial Blight": "Bacterial Blight",
        "Fusarium Wilt": "Fusarium Wilt",
        "Healthy Leaf": "Healthy",
        "Verticillium Wilt": "Verticillium Wilt",
    },
}


@login_required
def detection(request):

    if request.method == "POST":

        form = PredictionForm(request.POST, request.FILES)

        if form.is_valid():

            prediction = form.save(commit=False)
            prediction.user = request.user

            crop_name = prediction.crop.name.strip().lower()

            if crop_name not in DISEASE_MAPPING:
                messages.error(request, "Unsupported crop selected.")
                return redirect("detection")

            prediction.save()

            try:

                result = subprocess.run(
                    [
                        ML_PYTHON,
                        ML_SCRIPT,
                        crop_name,
                        prediction.leaf_image.path
                    ],
                    capture_output=True,
                    text=True,
                    check=True,
                    timeout=180
                )

                output = json.loads(result.stdout.strip())

                if "error" in output:
                    raise ValueError(output["error"])

                predicted_class = output["disease"]
                confidence = float(output["confidence"])

                disease_name = DISEASE_MAPPING[crop_name].get(
                    predicted_class
                )

                if not disease_name:
                    raise ValueError(
                        f"Unknown prediction class: {predicted_class}"
                    )

                disease = Disease.objects.filter(
                    crop=prediction.crop,
                    name__iexact=disease_name
                ).first()

                if not disease:
                    raise ValueError(
                        f"Disease '{disease_name}' not found in database."
                    )

                prediction.disease = disease
                prediction.confidence = confidence
                prediction.save()

                messages.success(
                    request,
                    f"Prediction successful! Disease: {disease.name} "
                    f"| Confidence: {confidence:.2f}%"
                )

            except subprocess.CalledProcessError as error:

                details = (error.stdout or error.stderr or str(error)).strip()

                messages.error(
                    request,
                    f"AI prediction failed: {details[-1000:]}"
                )

            except Exception as error:

                messages.error(
                    request,
                    f"Image uploaded, but prediction failed: {error}"
                )

            return redirect("detection")

    else:
        form = PredictionForm()

    return render(
        request,
        "crops/detection.html",
        {"form": form}
    )


@login_required
def prediction_history(request):

    predictions = Prediction.objects.filter(
        user=request.user
    ).order_by("-prediction_date")

    return render(
        request,
        "crops/history.html",
        {"predictions": predictions}
    )


@login_required
def feedback_view(request):

    if request.method == "POST":

        form = FeedbackForm(request.POST)

        if form.is_valid():

            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()

            messages.success(
                request,
                "Thank you! Your feedback has been submitted successfully."
            )

            return redirect("feedback")

    else:
        form = FeedbackForm()

    return render(
        request,
        "crops/feedback.html",
        {"form": form}
    )

@login_required
def fertilizer_recommendation(request):

    prediction = Prediction.objects.filter(
        user=request.user,
        disease__isnull=False
    ).select_related(
        "crop", "disease"
    ).order_by("-prediction_date").first()

    return render(
        request,
        "crops/recommendation.html",
        {"prediction": prediction}
    )


