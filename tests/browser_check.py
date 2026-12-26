"""Optional Playwright smoke test for the offline tools and worked example."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "hide-a-t-rex-from-mom"


def check(b, src, out):
    page=b.new_page(offline=True,viewport={'width':1300,'height':960},locale="en-US",accept_downloads=True)
    page.set_default_timeout(8000)
    errors=[]
    page.on("pageerror",lambda m: errors.append(str(m)))
    page.on("request",lambda r: errors.append(r.url) if r.url.startswith("http") else None)
    def views(stem):
        page.evaluate('window.scrollTo(0,0)')
        for w in [320,390,768,940,1300]:
            page.set_viewport_size({'width':w,'height':960})
            width=page.evaluate("document.documentElement.scrollWidth")
            if width>w: errors.append((stem,w,width))
            if stem in ('ccu','fun'):assert page.locator('.badge').is_visible()
    def val(i):return page.locator('#'+i).inner_text()
    def radio(row,a):page.locator('input[name="'+row+'"][value="'+str(a)+'"]').locator('..').click()
    def mode(m):page.click('button[data-mode='+m+']')
    def prompt():return page.input_value('#prompt')
    page.goto((ROOT / 'Start here.html').as_uri())
    views("welcome")
    assert page.locator("figure img").evaluate("e => e.naturalWidth > 0")
    page.locator('.actions a').first.click()
    assert page.input_value('#host') == 'other' and '$roblox-research' not in prompt()
    page.go_back()
    page.locator('.actions a').last.click()
    assert page.input_value('#host') == 'skill' and prompt().startswith('$roblox-research')
    page.goto((src/'Start here.html').as_uri())
    views("start")
    page.goto((src/'Start here.html').as_uri()+'#practice')
    assert page.locator('#practice').evaluate('e=>e.open')
    page.goto((src/'Start here.html').as_uri())
    assert prompt()=="$roblox-research co-op fishing"
    page.click('#example')
    page.fill('#topic','helado en el espacio')
    page.click('#example')
    assert prompt()=="$roblox-research helado en el espacio"
    mode("compare")
    assert "current trends" in prompt() and "First pick" in prompt()
    page.fill("#topic", "Quiet games on a train")
    page.select_option("#length", "quick")
    assert "Quiet games" in prompt() and "chat only" in prompt() and "ballot" not in prompt()
    page.select_option("#length", "auto")
    mode('motivation')
    page.fill('#topic','Why take the risky swing over the rooftops?')
    assert prompt().startswith('$roblox-research ') and 'rooftops' in prompt() and 'Quiet games' not in prompt()
    page.select_option('#host','other')
    assert 'rooftops' in prompt() and '$roblox' not in prompt() and 'hypothesis' in prompt()
    views('motivation prompt')
    mode('idea')
    assert 'helado' in prompt() and 'rooftops' not in prompt()
    mode('motivation')
    assert 'rooftops' in prompt()
    page.select_option('#host','skill')
    mode('review')
    page.fill('#topic','un amigo se cae y pierde la carrera')
    assert 'language of the topic' in prompt()
    page.fill('#language','Español')
    assert prompt().endswith('Reply in Español.')
    page.select_option('#host','other')
    assert '$roblox' not in prompt() and 'amigo' in prompt() and 'Español' in prompt()
    page.select_option('#length','quick')
    assert '250 words' in prompt()
    page.evaluate("""Object.defineProperty(navigator,'clipboard',{configurable:true,
        value:{writeText:async t=>{window.copiedText=t}}})""")
    page.click('#copy')
    page.wait_for_function('document.querySelector("#status").textContent.length>0')
    assert page.evaluate('window.copiedText')==prompt()
    page.evaluate("() => {navigator.clipboard.writeText=async()=>{throw new Error('Unavailable')}}")
    page.click('#copy')
    page.wait_for_function('document.querySelector("#status").textContent.includes("selected")')
    assert page.locator('#prompt').evaluate('e=>e.selectionStart===0 && e.selectionEnd===e.value.length')
    print('Copy test',val('status'))
    mode('trend')
    assert 'Top Trending' in prompt() and 'amigo' not in prompt()
    mode('numbers')
    page.click('#example')
    assert '1440' in prompt() and '8,400' in prompt()
    mode('idea')
    assert 'helado' in prompt() and '8,400' not in prompt()
    page.click('a[href="#setup"]')
    page.click('a[href="#help"]')
    for i in ['setup','help']: assert page.locator('#'+i).evaluate('e=>e.open')
    views('translated')
    print('Prompt builder checks passed')
    page.click('a.tool[href*="Why"]')
    def target():return page.locator('#jump').get_attribute('href')
    assert target()=='#action'
    page.fill('#action','swing across the roofs')
    page.fill('#goal','more tokens')
    assert target()=='#goal'
    page.fill('#goal','rescue the puppy')
    assert target()=='#cue'
    page.click('#example summary')
    assert 'rescue the puppy' in val('summary')
    page.click('#example summary')
    page.fill('#cue','I see paw prints on the opposite roof')
    page.fill('#payoff','I land on the far roof')
    page.fill('#reward','rope')
    page.fill('#change','rope')
    assert target()=='#change'
    page.fill('#change','I can reach the top floor')
    page.fill('#why','I can bring the puppy home')
    page.fill('#cost','I could fall')
    page.fill('#without','Try the longer swing')
    page.fill('#next','Try another rescue')
    page.fill('#prediction','Take the short route')
    page.fill('#falsifier','Take the short route')
    assert target()=='#falsifier'
    page.fill('#falsifier','Attempt the far roof instead')
    assert target()=='#observed' and 'Assumption' in val('evidence')
    setups=set()
    for k in ['action','reward','cost']:
        page.locator('input[name=test][value="'+k+'"]').locator('..').click()
        setups.add(val('setup'))
    assert len(setups)==3 and page.input_value('#cue').startswith('I see paw')
    page.fill('#observed','Tried long rope <twice>')
    views('motivation worksheet')
    with page.expect_download() as dl: page.click('#download')
    notes=dl.value.path().read_text(encoding="utf8")
    assert 'Tried long rope &lt;twice&gt;' in notes and 'I see paw prints' in notes and val('setup') in notes
    assert notes.index('Observed play')<notes.index('Tried long rope')
    assert page.pdf().startswith(b"%PDF")
    assert 'rescue the puppy' in page.locator('#paper').text_content()
    print('Player motivation checks passed')
    page.goto((src/'Start here.html').as_uri())
    page.click('a.tool[href*="First"]')
    views('first')
    page.fill('#title1','Auntie')
    page.fill('#premise1','Bake for wolves')
    page.fill('#title2','Hot air')
    page.fill('#premise2','Race above the wolves')
    page.click('#start')
    views('voting')
    assert "Auntie" not in val("options") and "Bake for wolves" in val("options")
    order=page.locator("#options input").evaluate_all("nodes=>nodes.map(n=>n.value)")
    assert order[-1]=="none" and not page.locator('#lock').is_enabled()
    def vote(i):
        page.locator('#options input[value="'+i+'"]').locator('..').click()
        page.click('#lock')
    vote("0")
    page.fill("#action","Decorate the cake")
    page.click("#finish")
    page.click("#next")
    assert order[0]!=page.locator("#options input").first.input_value()
    vote("none")
    assert not page.locator("#action").is_visible()
    page.click("#finish")
    page.click("#next")
    page.click("#cancel")
    page.click("#results")
    assert val("total")=="2 responses" and val('counts').count("1 / 2")==2
    with page.expect_download() as dl: page.click('#download')
    notes=dl.value.path().read_text(encoding="utf8")
    assert "Decorate the cake" in notes and "2 total" in notes and "None / keep scrolling" in notes
    page.click("#edit")
    page.click("#keep")
    assert val("total")=="2 responses"
    page.click("#edit")
    page.click("#discard")
    page.locator('input[name=mode][value=title]').locator("..").click()
    page.click("#start")
    assert "Auntie" in val("options") and "Bake for wolves" not in val("options")
    page.click("#cancel")
    page.click("#results")
    assert val("total")=="0 responses"
    print("First pick mode isolation, rotation and exports passed")
    page.goto((src/'Start here.html').as_uri())
    page.click('a.tool[href*="Fun"]')
    assert val('score')=='0 of 5 scored'
    page.fill('#scene','Build A')
    for i,v in enumerate([2,0,1,0,0],1):
        radio('row'+str(i),v)
        if i==3: assert val('score')=='3 of 5 scored' and '3 points' in val('coverage')
    assert val('score')=='3/10'
    page.fill('#note1','Muted mobile')
    page.fill('#change','Choose where to dig')
    page.fill('#retest','Watch for route changes')
    for invalid in ['12','no','4.5','4,,2','0','6 5 -1']:
        page.fill('#ratings',invalid)
        assert page.locator('#ratings').get_attribute('aria-invalid')=='true'
    page.fill('#ratings','1,1,10,10')
    page.fill('#invited','6')
    assert '5.5/10' in val('median') and 'n = 4/6' in val('median')
    assert 'Range 1–10' in val('spread') and '1 × 2' in val('spread') and '10 × 2' in val('spread')
    radio('mode','observed')
    assert val('score')=='0 of 5 scored'
    for id in ['note1','scene','change','retest','ratings','invited']:
        assert page.input_value('#'+id)=='',id
    page.fill('#scene','Build B')
    for i in range(1,6):radio('row'+str(i),2)
    assert val('score')=='10/10'
    page.fill('#ratings','2,3,3,2')
    page.fill('#invited','3')
    page.click('#download')
    assert page.locator('#invited').get_attribute('aria-invalid')=='true'
    page.fill('#invited','5')
    assert '2.5/10' in val('median')
    for m,good,bad,score,median,extra in [('concept','Build A','Build B','3/10','5.5/10','Range 1–10'),('observed','Build B','Build A','10/10','2.5/10','Range 2–3')]:
        radio('mode',m)
        assert val('score')==score and page.input_value('#scene')==good
        with page.expect_download() as dl:page.click('#download')
        txt=dl.value.path().read_text(encoding='utf8')
        print(dl.value.suggested_filename,len(txt))
        assert good in txt and bad not in txt and score in txt and median in txt and extra in txt,txt
        if m=='concept': assert 'Muted mobile' in txt and 'route changes' in txt
        else: assert 'Muted mobile' not in txt and 'route changes' not in txt
    views('fun')
    assert page.pdf().startswith(b"%PDF")
    page.goto((src/'Start here.html').as_uri())
    page.click('a.tool[href*="CCU"]')
    page.click('#example')
    print('Calculator',val('ccu1'),val('ccu2'),val('change'),val('focus'))
    assert [val(x) for x in ['ccu1','ccu2','change','focus']]==['125','99.17','−20.7%','Find the missing players']
    page.fill('#new1','5000')
    page.fill('#new2','1400')
    assert val('returning1')==val('returning2')=='7,000' and val('focus')=='Check first visits by source'
    views('ccu')
    page.fill('#new2','8401')
    assert 'cannot exceed' in val('errors')
    page.click('#clear')
    assert val('ccu1')=='—' and page.input_value('#minutes2')==''
    page.fill('#dau1','544')
    page.fill('#minutes1','10.4')
    page.click('#example')
    assert val('example')=='Restore my numbers' and not page.locator('#clear').is_visible()
    page.fill('#dau2','81')
    page.click('#example')
    assert page.input_value('#dau1')=='544' and page.input_value('#minutes1')=='10.4' and page.input_value('#dau2')==''
    print('Restored custom numbers')
    page.goto((out/'Test five.html').as_uri())
    views('trend')
    sec=page.locator('#top-playing-now')
    assert sec.locator('tbody tr:visible').count()==98
    sec.locator('select').select_option('both')
    assert sec.locator('tbody tr:visible').count()==1
    sec.locator('input').fill('Blox Fruits')
    page.emulate_media(media='print')
    print('Print filter:',sec.locator('.print-filter').inner_text())
    assert sec.locator('.print-filter').is_visible() and 'Showing 1 of 98 rows' in sec.locator('.print-filter').inner_text() and 'Both top 5s' in sec.locator('.print-filter').inner_text()
    page.emulate_media(media='screen')
    page.set_viewport_size({'width':320,'height':950})
    assert page.locator('td.count:visible').first.evaluate("el=>getComputedStyle(el).whiteSpace")=="nowrap"
    page.goto((EXAMPLE / "Trends.html").as_uri())
    page.locator("input[type='search']").last.fill("Eleons")
    assert page.locator("tr:visible").filter(has_text="Eleons").count() == 7
    page.goto((EXAMPLE / "First pick.html").as_uri())
    page.click("#start")
    assert "You fed your pet" in val("options")
    assert "Hide a T-Rex From Mom!" not in val("options")
    assert page.locator("#options input").count() == 4  # Three pitches and a skip.
    page.goto((EXAMPLE / "Sightlines.html").as_uri())
    for plan, frames in enumerate((3, 3, 4)):
        page.locator("nav button").nth(plan).click()
        for step in range(frames):
            assert f"{step + 1} of {frames}" in val("frame")
            scene = page.locator("#diagram").text_content()
            nose_visible = step > 0 if plan == 0 else step != 2
            assert ("Nose on left." in scene) == nose_visible
            views("inspection")
            page.check("#error")
            assert scene != page.locator("#diagram").text_content()
            page.click("#next")
        assert page.locator("#back").is_disabled()
    print("Example filters, ballot and inspection diagrams passed")
    page.close()
    if errors:
        raise AssertionError(f"Page errors, overflows or network attempts: {errors!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", type=Path, default=ROOT / "skills" / "roblox-research",
                        help="Extracted skill folder containing SKILL.md")
    src = parser.parse_args().skill.resolve()
    if not (src / "SKILL.md").is_file():
        parser.error(f"Missing SKILL.md in {src}")
    if not __debug__:
        parser.error("Run without -O to enable all browser checks.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        parser.error("Install the optional browser testing tools as described in tests/README.md.")
    sys.path.insert(0, str(src / "scripts"))
    from trend_board import render

    capture = json.loads((EXAMPLE / "trends.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as temp, sync_playwright() as pw:
        out = Path(temp)
        (out / "Test five.html").write_text(render(capture, limit=5), encoding="utf-8")
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None, headless=True)
        try:
            check(browser, src, out)
        finally:
            browser.close()
    print("Browser checks passed without external page requests.")


if __name__ == "__main__":
    main()
