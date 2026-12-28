import asyncio
from playwright.async_api import async_playwright
# (file, seed, kicker, script, h1, h2, sub, button, url)
pins = [
 ("Dec29_presupuesto-2027",21,"PRESUPUESTO FAMILIAR","Año nuevo, cuentas claras","Presupuesto","2027","Tu Excel bilingüe para la renta, el súper y el ahorro de cada mes","Plantillas en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec30_ahorro-2027",37,"PLANTILLAS EXCEL","Poquito a poquito","Tu ahorro","en 2027","Pon tu meta, apunta cada depósito y mira crecer tu guardadito","Plantillas en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec31_12-uvas-12-metas",53,"AÑO NUEVO · METAS","Con Dios por delante","12 uvas,","12 metas","Una meta de dinero por cada mes, escrita en tu planner 2027","Planner en Etsy","rinconcitodejenny.etsy.com"),
 ("Jan01_joyeria-ano-nuevo",71,"JOYERÍA · BOUTIQUE","Feliz 2027","Brilla en","tu año nuevo","Joyería bonita para estrenar en enero y brillar todo el año","Ver la boutique","elrinconcitodejennymx.com"),
 ("Jan02_itin-vigente",89,"ITIN · TAXES 2027","Antes de declarar","¿Tu ITIN","sigue vigente?","Si no lo usaste en 3 años seguidos, pudo vencer. Revísalo antes de tus taxes","Revisa tu ITIN","itin.pronto-form.com"),
 ("Jan03_biblia-2027",103,"RESET DE DOMINGO","Primer domingo del año","Tu Biblia","lista para 2027","Pestañas bonitas para encontrar cada libro rapidito y leer todos los días","Ver en Etsy","rinconcitodejenny.etsy.com"),
 ("Jan04_dinero-no-reclamado",127,"DINERO NO RECLAMADO","Empieza el año buscando","¿Texas te","debe dinero?","Depósitos, cheques y reembolsos olvidados. Te ayudo a buscarlo y reclamarlo","Búscalo aquí","prontorecovery.netlify.app"),
]
bow = open("bow.b64").read()
tpl = open("tpl_ny.html").read().replace("{{BOW}}", bow)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1000,"height":1500})
        pg.on("pageerror", lambda e: print("E", e))
        for name,seed,kick,script,h1,h2,sub,btn,url in pins:
            html = tpl.replace("let seed=11", f"let seed={seed}")
            for k,v in dict(KICK=kick,SCRIPT=script,H1=h1,H2=h2,SUB=sub,BTN=btn,URL=url).items():
                html = html.replace("{{"+k+"}}",v)
            await pg.set_content(html, wait_until="networkidle")
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"../../{name}.png")
        await b.close()
asyncio.run(main())
