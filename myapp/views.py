from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, get_user_model
from django.contrib.auth import logout as auth_logout
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
import logging


User = get_user_model()
logger = logging.getLogger(__name__)


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'login.html')

def signup(request):
    if request.method == 'POST':
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already taken.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            user.save()
            messages.success(request, f"Account created for {username}!")
            auth_login(request, user)
            return redirect('login')
    return render(request, 'signup.html')


def logout(request):
    auth_logout(request)
    return redirect('dashboard')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            contactdata = Contact.objects.create(name=name, email=email, message=message)
            messages.success(request, 'Your message has been sent')
        else:
            messages.error(request, 'All fields are required.')

    return render(request, 'contact.html')



def home(request):
    return render(request,'home.html')


def about(request):
    return render(request,'about.html')

def recognition(request):
    return render(request,'recognition.html')



def base(request):
    return render(request,'base.html')


def dashboard(request):
    return render(request,'dashboard.html')




from django.shortcuts import render
from django.core.files.storage import default_storage
from django.conf import settings
import os
import cv2
import numpy as np
from yoloface import face_analysis
from keras.models import load_model

model_age = load_model('best_model.keras')
model_gender = load_model('best_model_gender.keras')
label_gender = ['Male', 'Female']

def detect_image_view(request):
    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']
        image_path = default_storage.save(f'images/{image.name}', image)
        full_image_path = os.path.join(settings.MEDIA_ROOT, image_path)
        processed_img, results = detect_image(full_image_path)
        
        processed_image_name = f'processed_{image.name}'
        processed_image_path = os.path.join(settings.MEDIA_ROOT, processed_image_name)
        cv2.imwrite(processed_image_path, processed_img)
        
        processed_image_url = os.path.join(settings.MEDIA_URL, processed_image_name)
        return render(request, 'result.html', {'image_path': processed_image_url, 'results': results})
    return render(request, 'recognition.html')

def detect_image(url):
    img = cv2.imread(url)
    if img is None:
        return None, []

    face = face_analysis()
    _, box, _ = face.face_detection(image_path=url, model='full')
    results = []
    for x, y, w, h in box:
        # Draw red rectangle around the face
        cv2.rectangle(img, (x, y), (x + h, y + w), (0, 0, 255), 2)
        
        img_detect = cv2.resize(img[y:y + w, x:x + h], dsize=(50, 50)).reshape(1, 50, 50, 3)
        
        age = np.round(model_age.predict(img_detect / 255.))[0][0]
        gender_arg = np.round(model_gender.predict(img_detect / 255.)).astype(np.uint8)
        gender = label_gender[gender_arg[0][0]]
        
        # Draw red text
        cv2.putText(img, f'Age: {age}, {gender}', (x - 5, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, 
                    (0, 0, 255), 1, cv2.LINE_AA)
        
        results.append({'age': age, 'gender': gender})
    
    return img, results
