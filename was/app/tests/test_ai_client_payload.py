"""검사 호출만 temperature 0으로 보내는지 확인한다(실제 API 호출 없음)."""

import unittest
from unittest.mock import AsyncMock, MagicMock, patch

from app.services import ai_client


def _response(content: str):
    response = MagicMock()
    response.raise_for_status.return_value = None
    response.json.return_value = {
        "choices": [{"finish_reason": "stop", "message": {"content": content}}],
        "usage": {},
    }
    return response


class CompletionPayloadTests(unittest.IsolatedAsyncioTestCase):
    async def send(self, *, check: bool) -> dict:
        client = MagicMock()
        client.post = AsyncMock(return_value=_response('{"decision":"allow"}'))
        with patch.object(ai_client, "get_client", return_value=client), \
                patch.object(ai_client, "emit_ai_request_log"):
            await ai_client.completion(
                [{"role": "user", "content": "질문"}], "fake-key", "model",
                check=check, feature="tarot",
                phase="input_check" if check else "generation",
            )
        return client.post.await_args.kwargs["json"]

    async def test_check_calls_disable_sampling(self):
        payload = await self.send(check=True)
        self.assertEqual(payload["temperature"], 0)
        self.assertEqual(payload["response_format"], {"type": "json_object"})

    async def test_generation_keeps_default_temperature(self):
        payload = await self.send(check=False)
        self.assertNotIn("temperature", payload)
        self.assertNotIn("response_format", payload)


if __name__ == "__main__":
    unittest.main()
