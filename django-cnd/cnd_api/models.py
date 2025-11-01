from django.db import models

class DownloadLog(models.Model):
    cidade = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    ip_usuario = models.CharField(max_length=45, null=True, blank=True)
    data_hora = models.DateTimeField(auto_now_add=True)

    def as_dict(self):
        return {
            'id': self.id,
            'cidade': self.cidade,
            'status': self.status,
            'ip_usuario': self.ip_usuario,
            'data_hora': self.data_hora.isoformat(),
        }
