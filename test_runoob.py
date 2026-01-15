import re
from playwright.sync_api import Page, expect

def test_cainiao_playwright(page: Page):
    page.goto("https://www.runoob.com/playwright/playwright-tutorial.html")

    page.locator("#leftcolumn").get_by_role(
        "link", name="Playwright 简介"
    ).click()

    expect(
        page.get_by_role("link", name="Playwright 教程").nth(1)
    ).to_be_visible()

    page.get_by_text("在线实例").click()
    page.locator("#leftcolumn").get_by_role("link", name="Playwright 安装").click()
    page.get_by_role("link", name="Playwright 页面操作基础").click()
    page.get_by_role("link", name="Playwright Test").click()
