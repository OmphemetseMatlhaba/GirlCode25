from django.urls import path
from . import views

urlpatterns = [


    path('', views.home, name='home'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('browser', views.browser, name='browser'),
    path('reward', views.rewards, name='rewards'),
    path('insights', views.insights, name='insights'),
    path('digest', views.digest, name='digest'),
]
