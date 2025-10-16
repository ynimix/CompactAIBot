import os


class Config:
    def __init__(self):
        self.tg_api = os.environ.get("TG_TOKEN")
        self.ai_api = os.environ.get("AI_TOKEN")
        self.model = 'deepseek/deepseek-r1'
