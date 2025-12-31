import os
from django.core.wsgi import get_wsgi_application

# Gunicorn 등 WSGI 서버가 Django 앱을 로드할 때 사용하는 엔트리포인트
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "vulnsite.settings")
application = get_wsgi_application()
