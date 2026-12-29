from pathlib import Path
from playwright.sync_api import sync_playwright
from html.parser import HTMLParser
import re
import os
root=Path(__file__).parent
html=(root/'public/index.html').read_text()
assert '<script' not in html.lower()
assert 'Not yet released.' in html
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), args=['--no-sandbox'])
    for width,height,name in [(1280,950,'desktop'),(390,844,'mobile')]:
        page=browser.new_page(viewport={'width':width,'height':height}, device_scale_factor=1)
        errors=[]
        page.on('pageerror', lambda e: errors.append(str(e)))
        response=page.goto((root/'public/index.html').as_uri())
        assert page.title() == 'Juniper Linux :: Home'
        assert page.locator('h1').count()==1
        assert page.locator('main').is_visible()
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
        assert page.evaluate("Array.from(document.querySelectorAll('a[href^=\"#\"]')).every(a=>document.getElementById(a.hash.slice(1)))")
        assert page.evaluate("getComputedStyle(document.querySelector('.masthead')).backgroundColor") != 'rgba(0, 0, 0, 0)'
        toggle=page.get_by_role('checkbox', name='Dark mode')
        assert toggle.is_visible() and not toggle.is_checked()
        light=page.evaluate("getComputedStyle(document.querySelector('main section')).backgroundColor")
        assert light == 'rgb(255, 254, 246)', light
        toggle.focus()
        toggle.press('Space')
        assert toggle.is_checked()
        assert page.evaluate("getComputedStyle(document.documentElement).colorScheme") == 'dark'
        assert page.evaluate("getComputedStyle(document.querySelector('main section')).backgroundColor") == 'rgb(43, 53, 43)'
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
        page.screenshot(path=str(root/(name+'-dark.png')),full_page=True)
        toggle.uncheck()
        assert page.evaluate("getComputedStyle(document.querySelector('main section')).backgroundColor")==light
        page.locator('.topnav a[href="#download"]').click()
        assert page.evaluate('location.hash')=='#download'
        page.evaluate("history.replaceState(null,'',location.pathname); window.scrollTo(0,0)")
        assert not errors, errors
        page.screenshot(path=str(root/(name+'.png')),full_page=True)
        print(name, 'passed', page.evaluate('document.documentElement.scrollWidth'), 'px')
        page.close()
    browser.close()
print('All local checks passed')
