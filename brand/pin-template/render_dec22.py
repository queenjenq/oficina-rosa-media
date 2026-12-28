import asyncio
from playwright.async_api import async_playwright
# (file, season, kicker, script, h1, h2, sub, button, url)
pins = [
 ("Dec22_bolsa-croc-monos","xmas","TIKTOK SHOP · FINDS","Mi bolsa favorita","La bolsa croc","con moñitos","Rosa, práctica y con moños de satín que le puse yo","Ver en TikTok","@la.morenachina"),
 ("Dec23_nochebuena-sin-deudas","xmas","PRESUPUESTO FAMILIAR","Cena con paz","Nochebuena","sin deudas","Anota la cena, los regalos y el aguinaldo en un solo lugar","Plantillas en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec24_monos-nochebuena","xmas","BELLEZA Y CABELLO","Peinado en 5 minutos","Moños para","Nochebuena","Un moño de satín y lista para la foto familiar","Ver la boutique","elrinconcitodejennymx.com"),
 ("Dec25_gastos-navidad-excel","xmas","PLANTILLAS EXCEL","Feliz Navidad","¿Cuánto gastaste","en Navidad?","Mañana con cafecito, apunta todo en tu Excel bilingüe","Plantillas en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec26_xv-2027-aparta","ny","QUINCEAÑERA · 2027","Año nuevo, XV nuevos","Aparta tu","fecha 2027","Invitaciones y Photo Booth 360 para la fiesta de tu niña","Ver XV","xv.elrinconcitodejennymx.com"),
 ("Dec27_palabra-2027","ny","RESET DE DOMINGO","Con Dios por delante","Mi palabra","para 2027","Escríbela, ora por ella y ponla donde la veas cada día","Imprimibles en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec28_taxes-2027-orden","ny","TAXES · TEXAS","Empieza el año en orden","Tus taxes","sin estrés","Junta tus papeles en enero y aparta tu cita a tiempo","Aparta tu cita","pronto-form.com"),
]
bow = open("bow.b64").read()
tpls = {"xmas": open("tpl.html").read().replace("{{BOW}}", bow), "ny": open("tpl_ny.html").read().replace("{{BOW}}", bow)}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1000,"height":1500})
        pg.on("pageerror", lambda e: print("E", e))
        for name,season,kick,script,h1,h2,sub,btn,url in pins:
            html = tpls[season]
            for k,v in dict(KICK=kick,SCRIPT=script,H1=h1,H2=h2,SUB=sub,BTN=btn,URL=url).items():
                html = html.replace("{{"+k+"}}",v)
            await pg.set_content(html, wait_until="networkidle")
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"../../{name}.png")
        await b.close()
asyncio.run(main())
