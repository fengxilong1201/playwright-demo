#导入模块
#python内置的正则表达式模块
import re
#Page是playwright中的页面对象封装了浏览器页面的所有操作，expect为断言库
from playwright.sync_api import Page,expect

#验证页面标题
def test_has_title(page: Page):
    #打开playwright官网
    page.goto("https://playwright.dev")
    #核心断言，re.compile用于匹配正则表达式,to_have_title用于断言页面标题
    expect(page).to_have_title(re.compile("Playwright"))      

#验证跳转与元素显示
def test_get_started_link(page: Page): 
    page.goto("https://playwright.dev/") # Click the get started link. 
    page.get_by_role("link", name="Get started").click() # Expects page to have a heading with the name of Installation. 
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()
#解释上述代码``
    