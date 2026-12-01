# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "aws-sdk-bedrock-runtime~=0.13.1",
#     "textual~=8.2",
# ]
# ///
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Chat with Claude in your terminal, streamed from Amazon Bedrock.

The app runs on asyncio, so the async client streams the reply while the UI
stays responsive. No threads are needed.
"""

import os

from aws_sdk_bedrock_runtime import (
    AsyncBedrockRuntimeClient,
    AsyncBedrockRuntimeConfig,
)
from aws_sdk_bedrock_runtime.models import (
    ContentBlockDeltaText,
    ContentBlockText,
    ConverseStreamOutputContentBlockDelta,
    ConverseStreamOutputInternalServerException,
    ConverseStreamOutputModelStreamErrorException,
    ConverseStreamOutputServiceUnavailableException,
    ConverseStreamOutputThrottlingException,
    ConverseStreamOutputValidationException,
    Message,
)
from rich.console import Group
from rich.markdown import Markdown
from rich.markup import escape
from rich.text import Text
from textual import on, work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import VerticalScroll
from textual.widgets import Footer, Header, Input, Static

REGION = os.environ.get("AWS_REGION", "us-west-2")
MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "global.anthropic.claude-opus-5-5")
CODE_THEME = "nord"

STREAM_ERRORS = (
    ConverseStreamOutputInternalServerException,
    ConverseStreamOutputModelStreamErrorException,
    ConverseStreamOutputValidationException,
    ConverseStreamOutputThrottlingException,
    ConverseStreamOutputServiceUnavailableException,
)


class UserBubble(Static):
    DEFAULT_CSS = """
    UserBubble {
        background: $primary 20%;
        border-right: thick $primary;
        padding: 1 1;
        margin: 1 0 0 8;
    }
    """

    def __init__(self, text: str) -> None:
        super().__init__(escape(text))


class AssistantBubble(Static):
    DEFAULT_CSS = """
    AssistantBubble {
        background: $success 15%;
        border-left: thick $success;
        padding: 1 1;
        margin: 1 8 0 0;
    }
    """

    def __init__(self) -> None:
        self.chunks: list[str] = []
        super().__init__(self._render_body())

    @property
    def text(self) -> str:
        return "".join(self.chunks)

    def append(self, chunk: str) -> None:
        self.chunks.append(chunk)
        self.update(self._render_body())

    def show_error(self, message: str) -> None:
        self.update(self._render_body(Text(f"error: {message}", style="red")))

    def _render_body(self, *extra: Text) -> Group:
        body = Markdown(self.text, code_theme=CODE_THEME) if self.text else Text("…")
        return Group(body, *extra)


class ChatApp(App[None]):
    TITLE = "Claude on Amazon Bedrock"
    SUB_TITLE = "AWS SDK for Python v4"
    CSS = """
    #chat { width: 100%; height: 1fr; padding: 0 2 1 2; scrollbar-size-vertical: 1; }
    #input {
        margin: 0 3 1 2;
        padding: 0 1;
        background: transparent;
        border: round $primary 50%;
        border-title-color: $text-muted;
    }
    #input:focus { border: round $primary; background-tint: $foreground 0%; }
    """
    BINDINGS = [
        Binding("ctrl+c", "quit", "Quit", priority=True),
        Binding("ctrl+l", "clear", "Clear"),
    ]

    def __init__(self) -> None:
        super().__init__()
        self.theme = "catppuccin-frappe"
        self.history: list[Message] = []
        self.busy = False

    def compose(self) -> ComposeResult:
        yield Header()
        yield VerticalScroll(id="chat")
        prompt = Input(placeholder="Message Claude…", id="input")
        prompt.border_title = MODEL_ID
        yield prompt
        yield Footer()

    async def on_mount(self) -> None:
        config = await AsyncBedrockRuntimeConfig.resolve(region=REGION)
        self.bedrock = AsyncBedrockRuntimeClient(config=config)
        self.query_one("#input", Input).focus()

    async def on_unmount(self) -> None:
        await self.bedrock.close()

    @on(Input.Submitted, "#input")
    async def send(self, event: Input.Submitted) -> None:
        text = event.value.strip()
        if self.busy or not text:
            return
        event.input.value = ""
        self.busy = True

        chat = self.query_one("#chat", VerticalScroll)
        bubble = AssistantBubble()
        await chat.mount(UserBubble(text), bubble)
        # Follow the reply as it streams, until you scroll up to read.
        chat.anchor()

        self.history.append(Message(role="user", content=[ContentBlockText(text)]))
        self.stream_reply(bubble)

    @work(exclusive=True)
    async def stream_reply(self, bubble: AssistantBubble) -> None:
        try:
            stream = await self.bedrock.converse_stream(
                model_id=MODEL_ID, messages=self.history
            )
            async with stream:
                async for event in stream.output_stream:
                    if isinstance(event, STREAM_ERRORS):
                        error = event.value
                        raise RuntimeError(f"{type(error).__name__}: {error.message}")
                    if isinstance(event, ConverseStreamOutputContentBlockDelta):
                        delta = event.value.delta
                        if isinstance(delta, ContentBlockDeltaText):
                            bubble.append(delta.value)
        except Exception as error:
            bubble.show_error(str(error))
            self.history.pop()
        else:
            reply = Message(role="assistant", content=[ContentBlockText(bubble.text)])
            self.history.append(reply)
        finally:
            self.busy = False

    async def action_clear(self) -> None:
        if self.busy:
            return
        self.history.clear()
        await self.query_one("#chat", VerticalScroll).remove_children()


if __name__ == "__main__":
    ChatApp().run()
