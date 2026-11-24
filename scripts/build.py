"""Gera index.html a partir do painel. Uso: python3 scripts/build.py <painel.html> [config.json]
config.json: {"url": "https://xxxx.supabase.co", "key": "<chave publishable/anon>"}"""
import json, sys
src = open(sys.argv[1], encoding="utf-8").read()
cfg = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {"url": "", "key": ""}
marker = 'const SUPABASE = {url:"", key:""};'
assert src.count(marker) == 1, "marcador de configuração não encontrado"
src = src.replace(marker, "const SUPABASE = " + json.dumps({"url": cfg["url"], "key": cfg["key"]}) + ";")
i = src.index('<div id="intro"'); head, body = src[:i], src[i:]
html = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
  '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
  '<meta name="robots" content="noindex">\n<meta name="theme-color" content="#000000">\n'
  '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%229%22 fill=%22%23e11d48%22/%3E%3Ctext x=%2216%22 y=%2222%22 font-family=%22sans-serif%22 font-weight=%22600%22 font-size=%2217%22 fill=%22%23fff%22 text-anchor=%22middle%22%3EZ%3C/text%3E%3C/svg%3E">\n'
  '<style>body{margin:0}img{max-width:100%}:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}</style>\n'
  '<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Zavora">\n'
  '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.49.4/dist/umd/supabase.js"></script>\n'
  + head + '</head>\n<body>\n' + body + '\n</body>\n</html>\n')
open("index.html", "w", encoding="utf-8").write(html)
print("index.html gerado", "(com Supabase)" if cfg["url"] else "(sem Supabase: dados no navegador)")
