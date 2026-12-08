
"""
Так случайно получилось,
что у меня на пк была внебрачная дочка алисы эй ай - яндексгпт5-лайт,
так что она теперь работает поисковиком аудиторий
"""

import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen


class YandexGPT:
    MCP = "http://127.0.0.1:8000/mcp"
    OLLAMA = "http://127.0.0.1:11434/api/chat"
    MODEL = "yandexgpt:latest"
    LOG = Path(__file__).parent / "dialogues" / "yandexgpt.jsonl"

    def post(self, url: str, payload: dict) -> dict:
        headers = {"Content-Type": "application/json"}

        if url == self.MCP:
            headers["Accept"] = "application/json, text/event-stream"
            headers["MCP-Protocol-Version"] = "2025-11-25"

        request = Request(url, json.dumps(payload).encode(), headers)

        with urlopen(request, timeout=600) as response:
            body = response.read()
            result = json.loads(body) if body else {}
            status = response.status

        event = {
            "url": url,
            "request": payload,
            "status": status,
            "response": result,
        }

        with self.LOG.open("a", encoding="utf-8") as log:
            log.write(json.dumps(event, ensure_ascii=False) + "\n")

        return result

    def mcp(
        self,
        method: str,
        params: dict,
        request_id: int | None = None,
    ) -> dict:
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
        }

        if request_id is not None:
            payload["id"] = request_id

        response = self.post(self.MCP, payload)

        if "error" in response:
            raise RuntimeError(response["error"])

        result = response.get("result", {})

        if result.get("isError"):
            raise RuntimeError(result["content"])

        return result

    def connect(self) -> None:
        self.mcp("initialize", {
            "protocolVersion": "2025-11-25",
            "capabilities": {},
            "clientInfo": {
                "name": "ollama_chat",
                "version": "1.0",
            },
        }, 1)

        self.mcp("notifications/initialized", {})

    def ask(self, messages: list[dict], tools: list[dict]) -> dict:
        response = self.post(self.OLLAMA, {
            "model": self.MODEL,
            "messages": messages,
            "tools": tools,
            "stream": False,
            "options": {
                "temperature": 0,
                "num_predict": 512,
            },
        })

        return response["message"]

    def chat(self, question: str) -> str:
        self.LOG.parent.mkdir(parents=True, exist_ok=True)
        self.LOG.write_text("", encoding="utf-8")

        self.connect()

        listed = self.mcp("tools/list", {}, 2)["tools"]
        tool = next(t for t in listed if t["name"] == "lookup_club_room")

        tools = [{
            "type": "function",
            "function": {
                "name": tool["name"],
                "description": tool["description"],
                "parameters": tool["inputSchema"],
            },
        }]

        messages = [{"role": "user", "content": question}]

        print(f"Модель: {self.MODEL}")
        print(f"MCP: {self.MCP}")
        print(f"Вопрос: {question}")
        print(f"Журнал: {self.LOG}")

        message = self.ask(messages, tools)
        text = message["content"].strip()

        if not text.startswith("[TOOL_CALL_START]") or "\n" not in text:
            print(f"Ответ: {text}")
            return text

        name, raw_arguments = text.removeprefix(
            "[TOOL_CALL_START]"
        ).split("\n", 1)

        name = name.strip()

        if name != tool["name"]:
            raise RuntimeError(f"Неизвестный инструмент: {name}")

        arguments = json.loads(raw_arguments)

        print(f"Вызов: {name} {json.dumps(arguments, ensure_ascii=False)}")

        result = self.mcp("tools/call", {
            "name": name,
            "arguments": arguments,
        }, 3)

        result_text = json.dumps(result, ensure_ascii=False)
        print(f"Результат: {result_text}")

        messages.append(message)
        messages.append({
            "role": "tool",
            "name": name,
            "tool_name": name,
            "content": result_text,
        })

        answer = self.ask(messages, tools)["content"].strip()
        print(f"Ответ: {answer}")

        return answer


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else input("Вопрос: ")
    YandexGPT().chat(question)
