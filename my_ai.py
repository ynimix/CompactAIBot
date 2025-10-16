import requests

from config import Config


class AI:
    def __init__(self):
        self.config = Config()

    @staticmethod
    def process_content(content: str) -> str:
        """Очищает ответ модели от служебных тегов"""
        if not content:
            return ""
        return content.replace("<think>", "").replace("</think>", "").strip()

    def chat(self, prompt: str) -> str:
        """Отправляет запрос к OpenRouter API"""
        headers = {
            "Authorization": f"Bearer {self.config.ai_api}",
            "Content-Type": "application/json",
        }

        data = {
            "model": self.config.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False
        }

        url = "https://openrouter.ai/api/v1/chat/completions"

        try:
            resp = requests.post(url, headers=headers, json=data, timeout=60)
            resp.raise_for_status()
            j = resp.json()
            content = j["choices"][0]["message"]["content"]
            return self.process_content(content)
        except Exception as e:
            return f"Ошибка: {e}"

    def get_ai_response(self, prompt: str) -> str:
        """Простая обёртка для вызова модели"""
        return self.chat(prompt)


# Тестовый запуск
if __name__ == "__main__":
    ai = AI()
