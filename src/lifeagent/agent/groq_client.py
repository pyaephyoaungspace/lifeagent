import groq
from groq.types.chat import ChatCompletionMessageParam

from .base import ChatError
from .prompts import SYSTEM_PROMPT


class GroqProvider:
    def __init__(self, client: groq.Groq, model: str):
        self.client = client
        self.model = model

    def reply(self, history: list[tuple[str, str]], text: str) -> str:
        messages: list[ChatCompletionMessageParam] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        for question, answer in history:
            messages.append({"role": "user", "content": question})
            messages.append({"role": "assistant", "content": answer})
        messages.append({"role": "user", "content": text})

        try:
            response = self.client.chat.completions.create(
                model=self.model, messages=messages, max_completion_tokens=1024
            )
        except groq.AuthenticationError:
            raise ChatError(
                "Groq rejected the key. Check GROQ_API_KEY in .env."
            ) from None
        except groq.RateLimitError:
            raise ChatError(
                "Groq usage limit reached. Wait and try again later."
            ) from None
        except groq.APIConnectionError:
            raise ChatError(
                "Could not reach Groq. Check your internet connection."
            ) from None
        except groq.APIStatusError as exc:
            if exc.status_code in {400, 403, 404, 413}:
                raise ChatError(
                    f"Groq rejected the request ({exc.status_code}). Check GROQ_MODEL "
                    "and account access, or use /clear and shorten your message."
                ) from None
            raise ChatError(
                f"Groq error ({exc.status_code}). Try again later."
            ) from None
        except groq.GroqError:
            raise ChatError("Groq request failed. Try again later.") from None

        content = response.choices[0].message.content if response.choices else None
        if not content or not content.strip():
            raise ChatError("Groq returned an empty answer. Try rephrasing.")
        return content.strip()
