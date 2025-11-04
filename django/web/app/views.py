from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.db import connection
import os

# 플래그는 환경변수로 두는 게 깔끔 (docker-compose.yml에 추가)
FLAG = os.environ.get("CTF_FLAG", "CTF{example_flag}")

def index(request):
    problems = [
        {"id": "vuln", "title": "Alias-injection (SQLi) lab", "desc": "annotate() 취약성 재현 연습"},
    ]
    return render(request, "index.html", {"problems": problems})

def vuln(request):
    # 사용자 입력을 그대로 **kwargs로 전달하는 의도적 취약 엔드포인트(실습용)
    alias = request.GET.get("alias")
    mode = request.GET.get("mode")
    query_info = {}
    count = None
    try:
        # 이것은 교육용으로 의도적 취약 패턴을 사용함
        if mode == "example":
            qs = "SELECT id FROM app_item"  # 단순 조회
            with connection.cursor() as cur:
                cur.execute(qs)
                rows = cur.fetchall()
            count = len(rows)
            query_info['sql'] = qs
            query_info['mode'] = "example"
        elif alias:
            # 취약 패턴: annotate(**{ user_input: RawSQL('1') }) 형태를 흉내냄
            # 실제 ORM 대신 raw 쿼리로 alias 주입을 재현(간단)
            raw = f"SELECT 1 AS {alias} FROM app_item LIMIT 1;"
            with connection.cursor() as cur:
                cur.execute(raw)
                rows = cur.fetchall()
            query_info['sql'] = raw
            count = len(rows)
        else:
            query_info['info'] = "alias 값을 입력하고 실행 버튼을 눌러보세요."
    except Exception as e:
        # 에러 메시지와 가장 최근 쿼리(가능하면) 노출 — 학습 목적
        query_info['error'] = str(e)
    return render(
        request,
        "vuln.html",
        {
            "count": count,
            "query": query_info,
            "alias": alias or "",
            "mode": mode,
        },
    )

def flag_view(request):
    # 간단 플래그 검증 폼
    if request.method == "POST":
        guess = request.POST.get("flag")
        if guess and guess.strip() == FLAG:
            return render(request, "flag.html", {"ok": True, "flag": FLAG})
        else:
            return render(request, "flag.html", {"ok": False})
    return render(request, "flag.html", {})

def hint(request):
    # 토글 힌트: param으로 reveal=1 넣으면 힌트 보임
    reveal = request.GET.get("reveal") == "1"
    hint_text = "annotate(**kwargs)로 넘어간 alias를 의심하세요." if reveal else "힌트는 숨겨져 있습니다. reveal=1을 시도해보세요."
    return JsonResponse({"hint": hint_text, "reveal": reveal})
