from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # adicionado o caminho para o app members
    path('', include('members.urls')),
]
