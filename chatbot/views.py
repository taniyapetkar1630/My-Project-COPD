from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def chat_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '').lower()
            
            response_message = "I'm sorry, I didn't understand that. Can you ask about COPD symptoms, causes, or prevention?"
            
            if 'hello' in user_message or 'hi' in user_message:
                response_message = "Hello! I am the COPD Assistant. How can I help you today?"
            elif 'copd' in user_message and 'what' in user_message:
                response_message = "COPD (Chronic Obstructive Pulmonary Disease) is a chronic inflammatory lung disease that causes obstructed airflow from the lungs."
            elif 'symptom' in user_message:
                response_message = "Common symptoms include shortness of breath, wheezing, chest tightness, and a chronic cough."
            elif 'cause' in user_message:
                response_message = "The main cause of COPD is tobacco smoking. Long-term exposure to chemical fumes and dust can also cause it."
            elif 'prevention' in user_message or 'prevent' in user_message:
                response_message = "The best way to prevent COPD is to never smoke or to stop smoking. Avoiding lung irritants is also important."
            elif 'cure' in user_message:
                response_message = "There is currently no cure for COPD, but treatment can help manage symptoms and slow the progression of the disease."

            return JsonResponse({'response': response_message})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)
