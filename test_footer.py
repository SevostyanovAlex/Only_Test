from playwright.sync_api import Playwright, sync_playwright, expect


def test_footer(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(
        ignore_https_errors=True, viewport={"width":1900,"height":900}
        )
    page = context.new_page()
    page.goto("https://only.digital/")

    """Проверям наличие footer."""
    footer = page.locator("footer")
    try:
        expect(footer).to_be_visible(timeout=5000)
        print("footer найден")
        footer_exists = True
    except Exception:
        print("footer не найден")
        footer_exists = False

    """Прловерка наличия элементов в footer."""
    if footer_exists:

        """Проверка наличия логотипа."""
        logo = footer.locator(".Footer_logo__2QEhf")
        try:
            expect(logo).to_be_visible(timeout=3000)
            print("логотип найден")
        except Exception:
            print("логотип не найден")

        """Проверка наличия кнопки 'Начать проект'."""
        button = footer.get_by_role("button", name="Начать проект")
        try:
            expect(button).to_be_visible(timeout=3000)
            print("кнопка 'Начать проект' найдена")
        except Exception:
            print("кнопка 'Начать проект' не найдена")

        """Проверка наличия telegram."""
        telegram = footer.locator(".TelegramAlternative_root__7q06_")
        if telegram.count():
            text = telegram.locator("p.text1").text_content().strip()
            href = telegram.get_attribute("href") or ""
            print(f"Telegram найден: '{text}' | {href}")
        else:
            print("Telegram не найден")

    context.close()
    browser.close()


with sync_playwright() as playwright:
    test_footer(playwright)
