#!/usr/bin/env python3
"""PDF 번역기 웹 UI + PyMuPDF 레이아웃 번역 API."""
from __future__ import annotations

import hmac
import json
import logging
import re
import secrets
import shutil
import tempfile
import threading
import time
import webbrowser
from pathlib import Path

from flask import Flask, Response, abort, jsonify, request, send_file, send_from_directory

import ai_paper
from layout_engine import TranslationCancelled, translate_pdf_layout

ROOT = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=None)

# 요약·질문 API 열쇠. 아무 웹페이지나 이 PC의 Claude를 쓰지 못하게, 우리 화면(단일 HTML·/book/)에만 넣어 준다.
TOKEN_FILE = ROOT / ".ai_token"
if not TOKEN_FILE.exists():
    TOKEN_FILE.touch(mode=0o600)
    TOKEN_FILE.write_text(secrets.token_hex(24))
AI_TOKEN = TOKEN_FILE.read_text().strip()

_jobs: dict[str, dict] = {}
_jobs_lock = threading.Lock()


JOB_TTL_SEC = 60 * 60  # 끝난 작업은 1시간 뒤 임시폴더와 함께 정리


def _new_job() -> str:
    return secrets.token_hex(12)


def _purge_old_jobs() -> None:
    now = time.time()
    with _jobs_lock:
        old = [
            k
            for k, j in _jobs.items()
            if j["done"] and now - j.get("finished_at", now) > JOB_TTL_SEC
        ]
        for k in old:
            shutil.rmtree(_jobs.pop(k)["work"], ignore_errors=True)


@app.get("/")
def index():
    return send_from_directory(ROOT, "index.html")


BOOK = ROOT / "book"


@app.get("/book")
@app.get("/book/")
def book_index():
    html = (BOOK / "index.html").read_text(encoding="utf-8")
    if request.host.split(":")[0] in ("127.0.0.1", "localhost"):
        html = html.replace("const AI_TOKEN = '';", f"const AI_TOKEN = '{AI_TOKEN}';")
    resp = Response(html, mimetype="text/html")
    resp.headers["Cache-Control"] = "no-store"
    return resp


@app.get("/book/<path:path>")
def book_static(path: str):
    return send_from_directory(BOOK, path)


@app.get("/api/health")
def health():
    return jsonify({"ok": True, "engine": "pymupdf-layout"})


@app.after_request
def ai_cors(resp):
    # 단일 HTML(file://)과 거기서 연 읽기 탭은 Origin 이 "null" 이다. 허용은 열쇠로 가린다
    if request.path.startswith("/api/ai"):
        resp.headers["Access-Control-Allow-Origin"] = "*"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type, X-AI-Token"
        resp.headers["Access-Control-Allow-Private-Network"] = "true"
    return resp


@app.post("/api/ai")
def ai_ask():
    if not hmac.compare_digest(request.headers.get("X-AI-Token", "").encode(), AI_TOKEN.encode()):
        return jsonify({"error": "이 파일로는 AI 서버를 쓸 수 없습니다. build-single.py로 다시 만들어 주세요."}), 403
    body = request.get_json(silent=True) or {}
    paper, messages = body.get("paper"), body.get("messages")
    if not isinstance(paper, str) or not paper.strip() or not isinstance(messages, list) or not messages \
            or not all(isinstance(m, dict) for m in messages):
        return jsonify({"error": "문서 내용이나 질문이 비어 있습니다."}), 400
    images = []
    for im in (body.get("images") or [])[:16]:
        m = re.fullmatch(r"data:(image/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)", str(im.get("url") or ""))
        if m:
            images.append({"at": int(im.get("at") or 0), "type": m[1], "data": m[2]})
    events = ai_paper.stream(str(body.get("title") or ""), paper, messages, images)

    def lines():
        try:
            for ev in events:
                yield json.dumps(ev, ensure_ascii=False) + "\n"
        finally:
            events.close()

    return Response(lines(), mimetype="application/x-ndjson", headers={"Cache-Control": "no-store"})


@app.post("/api/translate/start")
def translate_start():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "PDF 파일이 필요합니다."}), 400
    src = request.form.get("src", "auto")
    tgt = request.form.get("tgt", "ko")
    if not tgt:
        return jsonify({"error": "목표 언어가 필요합니다."}), 400

    _purge_old_jobs()
    job_id = _new_job()
    work = Path(tempfile.mkdtemp(prefix="pdftr_"))
    inp = work / "input.pdf"
    out = work / "output.pdf"
    f.save(inp)

    cancel = threading.Event()
    state = {
        "cancel": cancel,
        "pct": 0,
        "status": "대기 중",
        "error": None,
        "done": False,
        "out": out,
        "work": work,
        "filename": Path(f.filename).stem + f"_{tgt}.pdf",
    }

    def run():
        try:

            def progress(pct, msg):
                state["pct"] = pct
                state["status"] = msg

            state["status"] = "시작"
            translate_pdf_layout(
                inp, out, src_lang=src, tgt_lang=tgt, cancel=cancel, progress_cb=progress
            )
        except TranslationCancelled:
            state["error"] = "cancelled"
            state["status"] = "취소됨"
        except Exception as e:
            state["error"] = str(e)
            state["status"] = "오류"
        finally:
            state["finished_at"] = time.time()
            state["done"] = True

    with _jobs_lock:
        _jobs[job_id] = state
    threading.Thread(target=run, daemon=True).start()
    return jsonify({"jobId": job_id})


@app.get("/api/translate/status/<job_id>")
def translate_status(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job:
        abort(404)
    return jsonify(
        {
            "pct": job["pct"],
            "status": job["status"],
            "done": job["done"],
            "error": job["error"],
            "downloadName": job.get("filename"),
        }
    )


@app.post("/api/translate/cancel/<job_id>")
def translate_cancel(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job:
        abort(404)
    job["cancel"].set()
    return jsonify({"ok": True})


@app.get("/api/translate/result/<job_id>")
def translate_result(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job:
        abort(404)
    if job["error"] == "cancelled":
        return jsonify({"error": "취소됨"}), 400
    if job["error"]:
        return jsonify({"error": job["error"]}), 500
    if not job["done"] or not job["out"].is_file():
        return jsonify({"error": "아직 완료되지 않았습니다."}), 409
    return send_file(
        job["out"],
        as_attachment=True,
        download_name=job["filename"],
        mimetype="application/pdf",
    )


def main():
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8765)
    p.add_argument("--no-browser", action="store_true")
    args = p.parse_args()
    url = f"http://{args.host}:{args.port}/"
    if not args.no_browser:
        threading.Thread(
            target=lambda: (time.sleep(0.8), webbrowser.open(url)), daemon=True
        ).start()
    print(f"PDF 번역기: {url}", flush=True)
    # 요청마다 찍히는 접속 로그를 끈다. 이 서버를 띄운 터미널/에이전트가 출력을 더 읽지
    # 않으면 로그 쓰기가 막혀 모든 요청 스레드가 멈추는 문제가 있었다(2026-12-17).
    logging.getLogger("werkzeug").setLevel(logging.ERROR)
    app.run(host=args.host, port=args.port, threaded=True)


if __name__ == "__main__":
    main()