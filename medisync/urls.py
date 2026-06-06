from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line connects our new hospital routing to the main project
    path('', include('hospital.urls')), 
]