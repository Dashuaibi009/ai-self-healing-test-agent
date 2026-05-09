from openai import OpenAI
import os


class FailureAnalysisAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com"
        )

    def analyze(self, error_log):

        prompt = f"""
你是一个自动化测试修复专家。

下面是测试失败日志：

{error_log}

请分析：

1. 失败原因
2. 如何修复
3. 返回新的 selector

只返回 selector。
"""

        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content