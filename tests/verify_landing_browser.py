"""Run with python tests/verify_landing_browser.py using Playwright and Microsoft Edge."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
SKILL_SOURCE = (
    "https://github.com/yhe05715-spec/AI-Native-Engineering/tree/main/"
    "engineering-template/ai-native-engineering"
)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def verify_landing(page, origin, language, width):
    en = language == "en"
    filename = "index.en.html" if en else "index.html"
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(f"{origin}/{filename}")

    page.get_by_role("link", name="Install Skill" if en else "安装 Skill").click()
    assert page.url.endswith("#start"), page.url
    prompts = page.locator("#prompts button")
    command = page.locator("#command")
    expect(prompts).to_have_count(4)
    expect(prompts.nth(0)).to_have_attribute("aria-pressed", "true")
    expect(command).to_contain_text("$skill-installer")
    expect(command).to_contain_text(SKILL_SOURCE)
    expect(page.locator("#skill-source")).to_have_attribute("href", SKILL_SOURCE)

    copy = page.get_by_role("button", name="Copy prompt" if en else "复制指令")
    copy.press("Enter")
    expect(page.get_by_role("status")).to_have_text("Copied" if en else "已复制")
    clipboard = page.evaluate("navigator.clipboard.readText()").replace("\r\n", "\n")
    assert clipboard == command.text_content(), repr(clipboard)

    prompts.nth(1).press("Enter")
    expect(prompts.nth(1)).to_have_attribute("aria-pressed", "true")
    expect(command).to_contain_text("$ai-native-engineering")
    expect(command).to_contain_text("Wait for my explicit approval" if en else "等我明确确认")

    prompts.nth(2).press("Enter")
    expect(prompts.nth(2)).to_have_attribute("aria-pressed", "true")
    expect(command).to_contain_text("Initialize an English project" if en else "初始化中文项目")
    expect(command).to_contain_text("DeveloperAgent")
    expect(command).to_contain_text("QaAgent")
    expect(command).to_contain_text("after QA passes" if en else "QA 通过后")

    prompts.nth(3).click()
    expect(command).to_contain_text("before implementation" if en else "先确认方案，再开始实现")
    for model in ("gpt-6.3-astra · high", "gpt-6.2-sol · high", "gpt-6.2-sol · medium"):
        expect(page.locator(".role-model").filter(has_text=model)).to_be_visible()
    expect(page.locator(".handoff")).to_contain_text("firsthand" if en else "亲自验证")

    expect(page.locator("#list li b")).to_have_text(["A2", "B", "A1"])
    page.locator("#filter").fill("A")
    expect(page.locator("#list li b")).to_have_text(["A2", "A1"])
    page.locator("#sort").click()
    expect(page.locator("#list li b")).to_have_text(["A1", "A2"])
    page.locator("#filter").clear()
    expect(page.locator("#list li b")).to_have_text(["A1", "B", "A2"])
    page.locator("#filter").fill(" a1 ")
    expect(page.locator("#list li b")).to_have_text(["A1"])
    page.locator("#filter").fill("zzz")
    expect(page.locator("#list")).to_have_text("No matches" if en else "没有匹配任务")
    page.locator("#reset").click()
    expect(page.locator("#list li b")).to_have_text(["A2", "B", "A1"])
    page.locator("#inspect").click()
    expect(page.locator("#filename")).to_have_text("003-sort/acceptance.md")
    page.locator("#iterations button").first.click()
    page.locator("#pages button").first.click()
    expect(page.locator("#filename")).to_have_text("001-create/spec.md")
    assert page.request.get(origin + "/" + page.locator("#raw").get_attribute("href")).ok

    document_width = page.evaluate("document.documentElement.scrollWidth")
    assert document_width <= width, f"{language}: content width {document_width}px exceeds {width}px"
    page.locator(".language").click()
    expect(page.locator("html")).to_have_attribute("lang", "zh-CN" if en else "en")
    assert not errors, errors
    print(f"{language} at {width}px: installation, approval, keyboard copy, layout and case explorer OK")


def main():
    handler = partial(QuietHandler, directory=str(ROOT))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as playwright:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        origin = f"http://127.0.0.1:{server.server_port}"
        try:
            browser = playwright.chromium.launch(channel="msedge")
            for width, height in ((320, 740), (1360, 900)):
                context = browser.new_context(viewport={"width": width, "height": height})
                context.grant_permissions(["clipboard-read", "clipboard-write"], origin=origin)
                for language in ("zh", "en"):
                    page = context.new_page()
                    verify_landing(page, origin, language, width)
                    page.close()
                context.close()
            browser.close()
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    main()
