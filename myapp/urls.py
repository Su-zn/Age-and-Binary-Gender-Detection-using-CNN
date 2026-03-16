from django.urls import path
from . import views
urlpatterns = [
    path('',views.dashboard,name='dashboard'),
    path('home/',views.home,name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('about/',views.about,name='about'),
    path('detect/',views.detect_image_view,name='detect'),
    path('recognition/',views.recognition,name='recognition'),
    path('logout/',views.logout,name='logout'),


]

