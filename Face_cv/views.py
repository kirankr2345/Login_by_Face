from django.shortcuts import render
import base64
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.files.base import ContentFile
from .models import *
import face_recognition

@csrf_exempt
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        face_image_data = request.POST.get('face_image')

        if not username:
            return JsonResponse({
                'status': 'error', 'message': 'Username is required'
            })
        if not face_image_data:
            return JsonResponse({
                'status': 'error', 'message': 'Face image data is required'
            })

        try:
            
            if ',' in face_image_data:
                face_image_data = face_image_data.split(",")[1]
            
            face_image = ContentFile(base64.b64decode(face_image_data), name=f'{username}.jpg')
        except (AttributeError, IndexError, ValueError) as e:
            return JsonResponse({
                'status': 'error', 'message': 'Invalid face image data'
            })

        try:
            user = User.objects.create_user(username=username, password='default_password')
        except Exception as e:
            return JsonResponse({
                'status': 'error', 'message': 'User Name already created'
            })

        UserImage.objects.create(user=user, face_image=face_image)
        return JsonResponse({
            'status': 'success', 'message': 'user register successfully'
        })


    
    return render(request, 'register.html')

@csrf_exempt
def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        face_image_data = request.POST.get('face_image')
        try:
            user = User.objects.filter(username = username)
        except user.DoesNotExist:

            
            return JsonResponse({
                'status' : 'error', 'message' : 'Username is not Valid'
            })
        face_image_data = face_image_data.split(",")[1]
        uploaded_image = ContentFile(base64.b64decode(face_image_data), name=f'{username}.jpg')

        uploaded_face_image = face_recognition.load_image_file(uploaded_image)
        uploaded_face_encoding = face_recognition.face_encoding(uploaded_face_image)
        
        if uploaded_face_encoding :
            uploaded_face_encoding = uploaded_face_encoding[0]
            user_image = UserImage.objects.filter(user = user).last()
            stored_face_image = face_recognition.load_image_file(user_image.face_image.path)

            if match[0]:
                return JsonResponse({'status' : 'success', 'message': 'logged in successfully'})
            
        return JsonResponse({
            'status':'error','message' : 'Not logged in'
        })

    return render(request, 'login.html')
