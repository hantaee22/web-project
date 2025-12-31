from django.urls import path
from . import views

# CTF 실습 페이지 라우팅 정의
urlpatterns = [
    path('', views.index, name='index'),
    path('vuln/', views.vuln, name='vuln'),
    path('flag/', views.flag_view, name='flag'),
    path('hint/', views.hint, name='hint'),
]
