#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    # Django 설정 모듈 지정 후 관리 커맨드 실행(entrypoint)
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "vulnsite.settings")
    try:
        from django.core.management import execute_from_command_line
    except Exception as exc:
        raise
    execute_from_command_line(sys.argv)
