# Отчет по ДЗ 5

Я нарешал на **10**

## 4. Готовый инструмент на localhost

- `initialize`: моя команда
```bash
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "initialize",
     "params": {
       "protocolVersion": "2025-11-25",
       "capabilities": {},
       "clientInfo": {
         "name": "Biba",
         "version": "2.2.8"
       }
     }
}' 
```
- и ответ
```bash
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 14:42:14 GMT
server: uvicorn
content-type: application/json
content-length: 277

{"jsonrpc":"2.0","id":"1","result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}%                 
```
- `notifications/initialized`: моя команда 
```bash
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "method": "notifications/initialized"
    }' 
```
и HTTP-статус
```bash
HTTP/1.1 202 Accepted
date: Fri, 18 Dec 2026 14:52:52 GMT
server: uvicorn
content-type: application/json
content-length: 0
```
- `tools/list`: моя команда 
```bash
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/list"
    }'
```
- и ответ
```bash
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 14:55:59 GMT
server: uvicorn
content-type: application/json
content-length: 336

{"jsonrpc":"2.0","id":"1","result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}}]}}%    
```
- `tools/call`: моя команда
```bash
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/call",
     "params": {
       "name": "ping",
       "arguments": {}
     }
    }'
```
- и ответ
```bash
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 15:02:13 GMT
server: uvicorn
content-type: application/json
content-length: 133

{"jsonrpc":"2.0","id":"1","result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}%   
```
- На что я посмотрел в `inputSchema`, чтобы выбрать аргументы:
на поле properties, но там ничего нет

## 6. Поиск аудитории на localhost

[tools](starter/tools.py)

[server](starter/server.py)

- Вывод тестов:
```bash
test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```
- Список инструментов после регистрации поиска:
```bash
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 15:41:57 GMT
server: uvicorn
content-type: application/json
content-length: 769

{"jsonrpc":"2.0","id":"1","result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}% 
```
- Мои вызовы для `orbit` и `ORBIT` и оба результата:
```bash
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/call",
     "params": {
       "name": "lookup_club_room",
       "arguments": {
         "club_id": "orbit"
       }
     }
    }'
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 15:44:51 GMT
server: uvicorn
content-type: application/json
content-length: 137
{"jsonrpc":"2.0","id":"1","result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}%                 
```

```bash
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/call",
     "params": {
       "name": "lookup_club_room",
       "arguments": {
         "club_id": "ORBIT"
       }
     }
    }'
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 15:45:00 GMT
server: uvicorn
content-type: application/json
content-length: 177

{"jsonrpc":"2.0","id":"1","result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}} 
```

## 8. Контейнер на ВМ

- Мои команды сборки и запуска:

[Dockerfile](starter/Dockerfile)

В папке с файлами:
```bash
sudo docker build -t server .
sudo docker run --name mcp_server -d -p 127.0.0.1:8000:8000 server
```
- Вывод одного сеанса на ВМ: `docker ps`, список инструментов и вызов поиска с результатом:
```bash
sudo docker ps
CONTAINER ID   IMAGE     COMMAND                  CREATED          STATUS          PORTS                      NAMES
14585a66181a   server    "python server.py --…"   26 seconds ago   Up 26 seconds   127.0.0.1:8000->8000/tcp   mcp_server
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "initialize",
     "params": {
       "protocolVersion": "2025-11-25",
       "capabilities": {},
       "clientInfo": {
         "name": "Biba",
         "version": "2.2.8"
       }
     }
   }'
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 20:20:18 GMT
server: uvicorn
content-type: application/json
content-length: 277

{"jsonrpc":"2.0","id":"1","result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "method": "notifications/initialized"
    }'
HTTP/1.1 202 Accepted
date: Fri, 18 Dec 2026 20:20:56 GMT
server: uvicorn
content-type: application/json
content-length: 0

curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "method": "tools/list"
    }'
HTTP/1.1 202 Accepted
date: Fri, 18 Dec 2026 20:21:26 GMT
server: uvicorn
content-type: application/json
content-length: 0

curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/list"
    }'
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 20:21:54 GMT
server: uvicorn
content-type: application/json
content-length: 769

{"jsonrpc":"2.0","id":"1","result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/call",
     "params": {
       "name": "lookup_club_room",
       "arguments": {
         "club_id": "orbit"
       }
     }
    }'
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 20:22:15 GMT
server: uvicorn
content-type: application/json
content-length: 137

{"jsonrpc":"2.0","id":"1","result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
curl -i -X POST 127.0.0.1:8000/mcp \
-H "Content-Type: application/json" \
-d '{"jsonrpc": "2.0",
     "id": "1",
     "method": "tools/call",
     "params": {
       "name": "lookup_club_room",
       "arguments": {
         "club_id": "ORBIT"
       }
     }
    }'
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 20:22:19 GMT
server: uvicorn
content-type: application/json
content-length: 177

{"jsonrpc":"2.0","id":"1","result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
```
![](pic/img_1.png)
![](pic/img.png)

## 10. Вопрос ассистенту

- Название клиента и способ подключения к серверу на ВМ (без секретов):

VS code, подключение строго по инструкции в starter/readme - проброс порта через ssh
- Запись диалога или скриншоты: вопрос, имя вызванного инструмента, аргументы, результат, итоговый ответ:
![](pic/img_2.png)
