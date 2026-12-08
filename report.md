# Отчет по ДЗ 5

Я нарешал на **10**

## 4. Готовый инструмент на localhost

Запуск сервера:

```bash
.venv/bin/python starter/server.py --host 127.0.0.1 --port 8000
```

### initialize

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}'
```

Ответ:

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 16:41:53 GMT
server: uvicorn
content-type: application/json
content-length: 275

{"jsonrpc":"2.0","id":1,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
```

Сервер вернул версию `2025-11-25`.

### notifications/initialized

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Ответ:

```http
HTTP/1.1 202 Accepted
date: Mon, 07 Dec 2026 16:41:53 GMT
server: uvicorn
content-type: application/json
content-length: 0

```

Ответ пустой.

### tools/list

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
```

Ответ:

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 16:41:53 GMT
server: uvicorn
content-type: application/json
content-length: 767

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

### tools/call

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ping","arguments":{}}}'
```

Ответ:

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 16:41:53 GMT
server: uvicorn
content-type: application/json
content-length: 131

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}
```

В `inputSchema` для `ping` пустой `properties`, обязательных аргов нет.
Так что передал `arguments: {}`.
Получил `pong`.

## 6. Поиск аудитории на localhost

- Код поиска в `starter/tools.py`.
- регистрация в `starter/server.py`.

### Тесты

Из папки `starter`:

```bash
../.venv/bin/python -m unittest discover -s tests -v
```

```text
test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

### tools/list

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":6,"method":"tools/list","params":{}}'
```

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 16:46:29 GMT
server: uvicorn
content-type: application/json
content-length: 767

{"jsonrpc":"2.0","id":6,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

### orbit

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":7,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
```

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 16:46:29 GMT
server: uvicorn
content-type: application/json
content-length: 135

{"jsonrpc":"2.0","id":7,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

### ORBIT

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":8,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'
```

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 16:46:29 GMT
server: uvicorn
content-type: application/json
content-length: 175

{"jsonrpc":"2.0","id":8,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
```

- `orbit` - `Б-204`
- `ORBIT` - `Клуб не найден`

Оба вызова с `isError: false`.

## 8. Контейнер на ВМ

Локально в Docker.

[starter/Dockerfile](starter/Dockerfile).

Сборка и запуск из папки `starter`:

```bash
docker build -t mcphw:latest .
docker run -d --name mcphw -p 127.0.0.1:8000:8000 mcphw:latest
```

```bash
docker ps
```

```text
CONTAINER ID   IMAGE          COMMAND                  CREATED          STATUS          PORTS                      NAMES
51958059e56a   mcphw:latest   "python server.py --…"   20 seconds ago   Up 19 seconds   127.0.0.1:8000->8000/tcp   mcphw
```

### initialize

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":9,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}'
```

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 17:04:54 GMT
server: uvicorn
content-type: application/json
content-length: 275

{"jsonrpc":"2.0","id":9,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
```

### notifications/initialized

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

```http
HTTP/1.1 202 Accepted
date: Mon, 07 Dec 2026 17:04:54 GMT
server: uvicorn
content-type: application/json
content-length: 0

```

### tools/list

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":10,"method":"tools/list","params":{}}'
```

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 17:04:54 GMT
server: uvicorn
content-type: application/json
content-length: 768

{"jsonrpc":"2.0","id":10,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

### orbit

```bash
curl -sS -i http://127.0.0.1:8000/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":11,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
```

```http
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 17:04:54 GMT
server: uvicorn
content-type: application/json
content-length: 136

{"jsonrpc":"2.0","id":11,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

## 10. Вопрос ассистенту

- Клиент: [ollama_chat.py](ollama_chat.py).
- Модель: [YandexGPT-5-Lite-8B-instruct](https://huggingface.co/yandex/YandexGPT-5-Lite-8B-instruct). (за яндексгпт5лайт же дают доп баллы?)
- Локальное имя в Ollama: `yandexgpt:latest`.

- Сервер в Docker: `http://127.0.0.1:8000/mcp`.
- Ollama `0.30.11`: `http://127.0.0.1:11434`.

Модель выбирает инструмент + аргументы. Клиент выполняет вызов и возвращает результат. Вызов модель выдаёт текстом после `[TOOL_CALL_START]`.

Запуск из папки проекта:

```bash
python3 ollama_chat.py 'Где встречается клуб с идентификатором orbit?'
```

Диалог:

```text
Модель: yandexgpt:latest
MCP: http://127.0.0.1:8000/mcp
Вопрос: Где встречается клуб с идентификатором orbit?
Журнал: /home/whiox/1 year/IPD/mcpHW/dialogues/yandexgpt.jsonl
Вызов: lookup_club_room {"club_id": "orbit"}
Результат: {"content": [{"text": "Б-204", "type": "text"}], "isError": false, "structuredContent": {"result": "Б-204"}}
Ответ: Клуб с идентификатором orbit встречается в комнате Б-204.
```

[Полный журнал запросов и ответов](dialogues/yandexgpt.jsonl).

### Установка среды:
- Модель: [GGUF](https://huggingface.co/yandex/YandexGPT-5-Lite-8B-instruct-GGUF/resolve/main/YandexGPT-5-Lite-8B-instruct-Q4_K_M.gguf)
- рядом с [Modelfile](Modelfile)

```bash
ollama create yandexgpt -f Modelfile
```

Проверил, видит ли модель результат инструмента. Взял историю основного диалога, заменил аудиторию в сообщении `tool` на `ТЕСТ-731` и повторил только последний запрос к Ollama. Модель ответила этой аудиторией. [лог запросов модели к ollama](dialogues/template-check.jsonl)
