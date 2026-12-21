"""Report the interactive A0 Lite lifecycle to its Herdr pane."""

from __future__ import annotations

import os
import subprocess
from collections.abc import Awaitable, Callable

from core.extensions import Call, after, wrap
from extensions.input import on_terminal

_SOURCE = "custom:a0lite"
_AGENT = "a0lite"
_reporter: tuple[str, str] | None = None


def _send(reporter: tuple[str, str], action: str, *args: str) -> bool:
    binary, pane = reporter
    try:
        result = subprocess.run(
            [
                binary,
                "pane",
                action,
                pane,
                "--source",
                _SOURCE,
                "--agent",
                _AGENT,
                *args,
            ],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=0.5,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return result.returncode == 0


@after("core.kernel.start")
def _started(call: Call) -> None:
    global _reporter
    pane = os.environ.get("HERDR_PANE_ID")
    if call.exception is None and pane and on_terminal():
        reporter = (os.environ.get("HERDR_BIN_PATH") or "herdr", pane)
        if _send(reporter, "report-agent", "--state", "idle"):
            _reporter = reporter


@wrap("extensions.agent.turn")
async def _turn(_call: Call, proceed: Callable[[], Awaitable[None]]) -> None:
    if _reporter is not None:
        _send(_reporter, "report-agent", "--state", "working")
    try:
        await proceed()
    finally:
        if _reporter is not None:
            _send(_reporter, "report-agent", "--state", "idle")


@after("extensions.commands.shutdown")
def _stopped(_call: Call) -> None:
    global _reporter
    if _reporter is not None:
        _send(_reporter, "release-agent")
        _reporter = None
