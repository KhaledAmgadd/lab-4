from django.contrib import admin
from django.urls import path
from myapp import views  # <-- import views from your app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('profile/', views.profile, name='profile'),  # <-- add this line
]
