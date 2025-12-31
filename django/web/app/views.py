from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.db import connection
import os

# CTF에서 사용되는 플래그를 환경변수로 로드(기본값은 예시)하며 코드에 노출되지 않게 함
FLAG = os.environ.get("CTF_FLAG", "CTF{example_flag}")

def index(request):
    # 노출된 문제 목록을 렌더링(실제 문제 페이지는 vuln 뷰)
    problems = [
        {"id": "vuln", "title": "Alias-injection (SQLi) lab", "desc": "annotate() 취약성 재현 연습"},
    ]
    return render(request, "index.html", {"problems": problems})

def vuln(request):
    # 사용자 입력(alias)을 그대로 쿼리 별칭으로 사용하는 의도적 취약 엔드포인트(CTF 실습용)
    alias = request.GET.get("alias")
    mode = request.GET.get("mode")
    query_info = {}
    count = None
    try:
        # 이것은 교육용으로 의도적 취약 패턴을 사용함
        if mode == "example":
            # 안전한 기본 예시: 단순 select로 연결 확인
            qs = "SELECT id FROM app_item"  # 단순 조회
            with connection.cursor() as cur:
                cur.execute(qs)
                rows = cur.fetchall()
            count = len(rows)
            query_info['sql'] = qs
            query_info['mode'] = "example"
        elif alias:
            # 취약 패턴: annotate(**{user_input: RawSQL('1')})를 흉내 내며 별칭 자리에 사용자 입력을 삽입
            # ORM을 쓰지 않고 raw SQL을 직접 만들어 alias를 주입해 CVE-2025-59681 상황을 재현
            raw = f"SELECT 1 AS {alias} FROM app_item LIMIT 1;"
            with connection.cursor() as cur:
                cur.execute(raw)
                rows = cur.fetchall()
            query_info['sql'] = raw
            count = len(rows)
        else:
            # alias 미입력 시 안내 문구만 제공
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
    # 사용자가 제출한 문자열이 실제 플래그와 일치하는지 확인하는 간단한 폼 처리
    if request.method == "POST":
        guess = request.POST.get("flag")
        if guess and guess.strip() == FLAG:
            return render(request, "flag.html", {"ok": True, "flag": FLAG})
        else:
            return render(request, "flag.html", {"ok": False})
    return render(request, "flag.html", {})

def hint(request):
    # GET 파라미터 reveal=1 로 힌트 노출을 제어(프론트에서 토글 가능)
    reveal = request.GET.get("reveal") == "1"
    hint_text = "annotate(**kwargs)로 넘어간 alias를 의심하세요." if reveal else "힌트는 숨겨져 있습니다. reveal=1을 시도해보세요."
    return JsonResponse({"hint": hint_text, "reveal": reveal})
