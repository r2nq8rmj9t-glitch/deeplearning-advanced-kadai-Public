from django.shortcuts import render
from django.conf import settings
from .forms import ImageUploadForm
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.vgg16 import preprocess_input, decode_predictions
from io import BytesIO
import os
import numpy as np


def predict(request):
    if request.method == 'GET':
        form = ImageUploadForm()
        return render(request, 'home.html', {'form': form})

    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            img_file = form.cleaned_data['image']

            # ===== 前処理（VGG16仕様：224×224・RGBA→RGB対応）=====
            img_bytes = BytesIO(img_file.read())

            # RGBA画像（透過PNG）はRGBに変換してから処理する
            from PIL import Image as PILImage
            pil_img = PILImage.open(img_bytes)
            if pil_img.mode != 'RGB':
                pil_img = pil_img.convert('RGB')
            pil_img = pil_img.resize((224, 224))

            img_array = img_to_array(pil_img)
            img_array = np.expand_dims(img_array, axis=0)   # (1, 224, 224, 3) に変形
            img_array = preprocess_input(img_array)          # VGG16専用前処理

            # ===== VGG16モデル読み込みと判定 =====
            model_path = os.path.join(
                settings.BASE_DIR, 'prediction', 'models', 'vgg16.h5'
            )
            model = load_model(model_path)
            result = model.predict(img_array)

            # ===== 上位5カテゴリを取得 =====
            decoded = decode_predictions(result, top=5)[0]

            # テンプレートに渡しやすい形に整形
            predictions = [
                {
                    'rank': i + 1,
                    'label': label.replace('_', ' ').title(),
                    'prob': round(float(prob) * 100, 2),
                }
                for i, (_, label, prob) in enumerate(decoded)
            ]

            # ===== 画像データ（Base64）を受け取る =====
            img_data = request.POST.get('img_data')

            return render(request, 'home.html', {
                'form': form,
                'predictions': predictions,
                'img_data': img_data,
            })

        else:
            form = ImageUploadForm()
            return render(request, 'home.html', {'form': form})
