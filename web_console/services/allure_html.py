"""为单次执行生成可独立打开的 Allure HTML。"""

import asyncio
from collections.abc import Awaitable, Callable
import os
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory

from core.execution.models import RunCommand
from core.execution.subprocess_runner import run_subprocess, terminate_process


REPORT_PATH = Path("allure-html/index.html")
REPORT_TIMEOUT_SECONDS = 60


async def generate_allure_html(
    artifact_dir: Path,
    on_line: Callable[[str], Awaitable[None]],
    on_started: Callable[[asyncio.subprocess.Process], Awaitable[None]],
) -> None:
    results = artifact_dir / "allure-results"
    if not any(results.glob("*-result.json")):
        return
    npx = which("npx")
    if npx is None:
        await on_line("无法生成 Allure HTML，请安装 Node.js 以提供 npx。")
        return

    process = None

    async def started(child: asyncio.subprocess.Process) -> None:
        nonlocal process
        process = child
        await on_started(child)

    try:
        await on_line("正在生成 Allure HTML 报告…")
        with TemporaryDirectory(prefix=".allure-", dir=artifact_dir) as staging:
            output = Path(staging)
            command = RunCommand(
                argv=(
                    npx, "--yes", "--prefer-offline", "allure@3.33.0", "awesome", str(results),
                    "--single-file", "--lang", "zh", "--group-by", "epic,feature,story",
                    "--output", str(output), "--name", "Mango Pytest · Allure",
                ),
                cwd=artifact_dir,
                environment=os.environ.copy(),
                display="Allure 3 单文件报告",
            )
            try:
                status = await asyncio.wait_for(
                    run_subprocess(command, on_line, started), REPORT_TIMEOUT_SECONDS,
                )
            finally:
                if process is not None and process.returncode is None:
                    await terminate_process(process)
            generated = output / "index.html"
            if status != 0 or not generated.is_file() or not generated.stat().st_size:
                await on_line(f"Allure HTML 未生成（退出码 {status}），仍可查看测试结果。")
                return
            report = artifact_dir / REPORT_PATH
            report.parent.mkdir(exist_ok=True)
            generated.replace(report)
            await on_line("Allure HTML 报告已生成。")
    except asyncio.TimeoutError:
        await on_line("Allure HTML 生成超时，仍可查看测试结果。")
    except OSError as exc:
        await on_line(f"无法生成 Allure HTML：{exc}")
