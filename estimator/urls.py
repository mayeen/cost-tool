from django.urls import path
from . import views

urlpatterns = [
    path("", views.cost, name="cost"),
    path("immigration/", views.immigration, name="immigration"),    
    path("voice/token/", views.speech_token, name="speech_token"),
    path("voice/parse/", views.voice_parse, name="voice_parse"),
]