from django.urls import path, include

urlpatterns = [
    path('api/', include('cnd_api.urls')),
]
