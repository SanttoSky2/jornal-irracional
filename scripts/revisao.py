#!/usr/bin/env python3
"""Triagem pública e limitada. Nunca publica, altera contas nem valida fatos."""
import concurrent.futures
import datetime as dt
import html
import re
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

TIMEOUT = 10
LIMIT = 8_000_000
TARGETS = {
    'Site PT': 'https://santtosky2.github.io/jornal-irracional/',
    'Site JA': 'https://santtosky2.github.io/jornal-irracional/ja.html',
    'Site RU': 'https://santtosky2.github.io/jornal-irracional/ru.html',
    'Edição PT 31/12/2026': 'https://santtosky2.github.io/jornal-irracional/edicao-2026-12-31.html',
    'YouTube': 'https://youtube.com/@jornalirracionaloficial',
    'Threads': 'https://www.threads.com/@ojornalirracional',
    'Kwai': 'https://kwai-video.com/u/@jornalirracion000/EQE5CHd9',
    'TikTok': 'https://www.tiktok.com/@jornalirracionall',
    'Instagram': 'https://www.instagram.com/ojornalirracional/',
    'X': 'https://x.com/JIrracionalBR',
    'Facebook': 'https://www.facebook.com/61598389733065',
}
MONTHS = {'janeiro':1,'fevereiro':2,'março':3,'abril':4,'maio':5,'junho':6,'julho':7,'agosto':8,'setembro':9,'outubro':10,'novembro':11,'dezembro':12}

def edition_date(page):
    # Somente o padrão explícito em português. Outros formatos exigem revisão humana.
    text = html.unescape(re.sub(r'<[^>]+>', ' ', page))
    m = re.search(r'edição\s+de\s+hoje\s*[·:—-]?\s*(?:[^\W\d_][\wçãé-]*\s*,?\s*)?(?<!\d)(\d{1,2})(?!\d)\s+de\s+([a-zç]+)\s+de\s+(20\d{2})', text, re.I)
    if not m or m.group(2).lower() not in MONTHS:
        return None
    try:
        return dt.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
    except ValueError:
        return None

def check_date(page, today):
    found = edition_date(page)
    if found is None:
        return 'INCONCLUSIVO: data explícita da chamada não reconhecida; revisar manualmente.'
    if found != today:
        return f'ALERTA: chamada “edição de hoje” indica {found.isoformat()}, mas a data em Brasília é {today.isoformat()}; confirmar contexto.'
    return f'OK limitado: data reconhecida da chamada coincide com {today.isoformat()}; não valida o conteúdo.'

def fetch(item):
    name, url = item
    request = urllib.request.Request(url, headers={'User-Agent':'JornalIrracionalRevisao/1.0 (public-read-only)'})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as r:
            data = r.read(LIMIT + 1)
            if len(data) > LIMIT:
                return name, url, 'INCONCLUSIVO: resposta ultrapassa limite de leitura.'
            if name == 'Site PT':
                return name, url, check_date(data.decode('utf-8', errors='replace'), dt.datetime.now(ZoneInfo('America/Sao_Paulo')).date())
            return name, url, f'INCONCLUSIVO: HTTP {r.status}; conteúdo, conta, fontes, legendas e acesso ainda precisam de revisão humana.'
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
        return name, url, f'INCONCLUSIVO: consulta indisponível ({type(e).__name__}); não significa ausência de conteúdo.'

def main():
    now = dt.datetime.now(ZoneInfo('America/Sao_Paulo')).strftime('%Y-%m-%d %H:%M %Z')
    print(f'# Triagem Jornal Irracional — {now}\n')
    print('Leitura pública limitada; não verifica verdade, qualidade editorial, licença, autoria ou permissão.\n')
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(fetch, TARGETS.items()))
    for name, url, result in results:
        print(f'- **{name}**: {result} {url}')
    print('\n## Revisão humana obrigatória\n')
    print('- Conferir cada fato, fonte direta, data/fuso e prazo de validade.')
    print('- Comparar PT/JA/RU, imagens, contexto e distinção entre sátira e fato.')
    print('- Conferir destino de cada postagem, vídeo, áudio, legenda, acessibilidade e licença por plataforma.')
    print('- Registrar evidência, risco, responsável e pendência. Sem credenciais ou dados privados no Git público.')
    print('- Testar ao vivo após publicação aprovada; sem aprovação direta não publicar, apagar nem gastar.')
    print('\nUm HTTP 200 não comprova publicação, propriedade, qualidade nem funcionamento. A triagem não representa todas as plataformas possíveis.')

if __name__ == '__main__':
    main()
