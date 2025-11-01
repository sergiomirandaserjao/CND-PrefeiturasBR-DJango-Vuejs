from django.urls import path
from .views import ConsultaCNDView, DownloadCNDView, LogsView

urlpatterns = [
    path('cnd/<str:cidade>/', ConsultaCNDView.as_view(), name='consulta_cnd'),
    path('cnd/download/<str:cidade>/', DownloadCNDView.as_view(), name='download_cnd'),
    path('logs/', LogsView.as_view(), name='logs'),
]
