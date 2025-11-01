import json
from django.http import JsonResponse, HttpResponse, FileResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import DownloadLog
from django.conf import settings
import os

# Mock CND data
CND_DATA = {
    'sao_paulo': {'cidade':'São Paulo','status':'Emitida','pdf':'/static/pdfs/sp-cnd.pdf'},
    'curitiba': {'cidade':'Curitiba','status':'Emitida','pdf':'/static/pdfs/curitiba-cnd.pdf'},
    'porto_alegre': {'cidade':'Porto Alegre','status':'Emitida','pdf':'/static/pdfs/portoalegre-cnd.pdf'},
}

class ConsultaCNDView(View):
    def get(self, request, cidade):
        key = cidade.lower()
        data = CND_DATA.get(key)
        if not data:
            return JsonResponse({'error':'Cidade não suportada'}, status=404)
        return JsonResponse(data)

@method_decorator(csrf_exempt, name='dispatch')
class DownloadCNDView(View):
    def post(self, request, cidade):
        key = cidade.lower()
        entry = CND_DATA.get(key)
        ip = request.META.get('REMOTE_ADDR')
        if not entry:
            DownloadLog.objects.create(cidade=cidade, status='Cidade não suportada', ip_usuario=ip)
            return JsonResponse({'error':'Cidade não suportada'}, status=404)
        # Log success
        DownloadLog.objects.create(cidade=cidade, status='Download solicitado', ip_usuario=ip)
        # Return JSON with pdf_url (frontend will download)
        pdf_url = request.build_absolute_uri(entry['pdf'])
        return JsonResponse({'pdf_url': pdf_url})

class LogsView(View):
    def get(self, request):
        logs = DownloadLog.objects.all().order_by('-data_hora')[:200]
        data = [l.as_dict() for l in logs]
        return JsonResponse(data, safe=False)
