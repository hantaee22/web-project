from django.contrib import admin
from django.urls import path, include

# 전역 URL 설정: 앱 라우터와 관리자 페이지를 연결
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("app.urls")),
]
