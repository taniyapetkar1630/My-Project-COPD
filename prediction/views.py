from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Prediction
from .ml_model import predict_audio

@login_required
def predict_view(request):
    if request.method == 'POST' and request.FILES.get('audio_file'):
        audio_file = request.FILES['audio_file']
        
        # Save placeholder first to get path (or handle in memory if preferred)
        prediction_instance = Prediction(
            user=request.user,
            audio_file=audio_file,
            prediction_result="Processing..."
        )
        prediction_instance.save()
        
        # Process audio
        file_path = prediction_instance.audio_file.path
        result, confidence = predict_audio(file_path)
        
        # Update result
        prediction_instance.prediction_result = result
        prediction_instance.confidence_score = confidence
        prediction_instance.save()
        
        return render(request, 'result.html', {'prediction': prediction_instance})
    
    return render(request, 'predict.html')
