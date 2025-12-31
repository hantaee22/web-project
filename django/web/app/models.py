from django.db import models


class Item(models.Model):
    # 취약 실습용 더미 테이블(데이터 개수만 확인)
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class FlagSecret(models.Model):
    # 플래그 본문을 DB에 저장한다고 가정한 모델(직접 사용되진 않지만 시나리오 설명용)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "FlagSecret"
