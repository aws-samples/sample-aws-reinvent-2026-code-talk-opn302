# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "aws-sdk-transcribe-streaming[awscrt]~=0.13.1",
#     "sounddevice~=0.5.3",
# ]
# ///
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Transcribe your microphone in real time with Amazon Transcribe Streaming.

The client sends audio and receives transcripts over one bidirectional event
stream, so both directions run at the same time.
"""

import asyncio
import os
import sys
from collections.abc import AsyncIterator
from typing import Any

import sounddevice
from aws_sdk_transcribe_streaming import (
    AsyncTranscribeStreamingClient,
    AsyncTranscribeStreamingConfig,
)
from aws_sdk_transcribe_streaming.models import (
    AudioEvent,
    AudioStream,
    AudioStreamAudioEvent,
    TranscriptResultStream,
    TranscriptResultStreamTranscriptEvent,
)
from smithy_core.aio.interfaces.eventstream import (
    AsyncEventPublisher,
    AsyncEventReceiver,
)
from smithy_http.aio.crt import AWSCRTHTTPClient

REGION = os.environ.get("AWS_REGION", "us-west-2")
SAMPLE_RATE = 16000


async def mic_stream() -> AsyncIterator[bytes]:
    # sounddevice calls `callback` on its own thread. Hand each block of audio
    # to the event loop through a queue.
    loop = asyncio.get_running_loop()
    queue: asyncio.Queue[bytes] = asyncio.Queue()

    def callback(indata: Any, frames: int, time: Any, status: Any) -> None:
        loop.call_soon_threadsafe(queue.put_nowait, bytes(indata))

    # The audio format must match what Amazon Transcribe expects for the
    # language. For details, see
    # https://docs.aws.amazon.com/transcribe/latest/dg/streaming.html
    stream = sounddevice.RawInputStream(
        channels=1,
        samplerate=SAMPLE_RATE,
        callback=callback,
        blocksize=1024 * 2,
        dtype="int16",
    )
    with stream:
        while True:
            yield await queue.get()


async def send_audio(input_stream: AsyncEventPublisher[AudioStream]) -> None:
    async for chunk in mic_stream():
        await input_stream.send(
            AudioStreamAudioEvent(value=AudioEvent(audio_chunk=chunk))
        )


async def print_transcripts(
    output_stream: AsyncEventReceiver[TranscriptResultStream],
) -> None:
    async for event in output_stream:
        # Skip events that aren't transcripts.
        if not isinstance(event, TranscriptResultStreamTranscriptEvent):
            continue
        transcript = event.value.transcript
        if transcript is None:
            continue
        for result in transcript.results or []:
            for alternative in result.alternatives or []:
                print(alternative.transcript)


async def main() -> None:
    # Event streams need HTTP/2, so use the AWS CRT HTTP client.
    config = await AsyncTranscribeStreamingConfig.resolve(
        region=REGION,
        transport=AWSCRTHTTPClient(),
    )
    async with AsyncTranscribeStreamingClient(config=config) as transcribe:
        stream = await transcribe.start_stream_transcription(
            language_code="en-US",
            media_sample_rate_hertz=SAMPLE_RATE,
            media_encoding="pcm",
        )
        _, output_stream = await stream.await_output()

        print("Start talking to see transcription. Press Ctrl+C to stop.")
        # Send audio and print transcripts at the same time.
        await asyncio.gather(
            send_audio(stream.input_stream),
            print_transcripts(output_stream),
        )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nExiting.")
        sys.exit(0)
