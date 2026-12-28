import asyncio
from playwright.async_api import async_playwright
pins = [
 ("Dec15_enero-sin-sustos","PRESUPUESTO · ETSY","Para enero","Enero sin","sustos","Tu presupuesto bilingüe listo para el año nuevo","Plantillas en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec16_regalo-ultimo-minuto","IMPRIMIBLES · DESCARGA","Llega al instante","Regalo de","último minuto","Planners e imprimibles que se descargan hoy","Ver en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec17_joyeria-que-brilla","EL RINCONCITO DE JENNY","Para regalar","Regalitos","que brillan","Joyería bonita para mamá, la tía y tu amiga","Ver la tienda","elrinconcitodejennymx.com"),
 ("Dec18_metas-2027-excel","PLANTILLAS EXCEL","Tu negocio en 2027","Metas y ventas","en un Excel","Lleva tus números claritos, en español y en inglés","Plantillas en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec19_xv-2027","QUINCEAÑERA · 2027","Tu XV empieza hoy","Invitaciones","y Photo Booth 360","Aparta tu fecha antes de que se llene el calendario","Ver XV","xv.elrinconcitodejennymx.com"),
 ("Dec20_reset-gratitud","RESET DE DOMINGO","Cierra el año","Gracias,","Señor","Una lista de gratitud para cerrar el 2026 en paz","Imprimibles en Etsy","rinconcitodejenny.etsy.com"),
 ("Dec21_itin-vence","ITIN · TEXAS","Antes de los taxes","¿Tu ITIN","sigue vigente?","Si no se usó en 2023, 2024 ni 2025, vence este 31 de diciembre","Revisa tu ITIN","itin.pronto-form.com"),
]
tpl = open("tpl.html").read().replace("{{BOW}}", open("bow.b64").read())
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1000,"height":1500})
        pg.on("pageerror", lambda e: print("E", e))
        for name,kick,script,h1,h2,sub,btn,url in pins:
            html = tpl
            for k,v in dict(KICK=kick,SCRIPT=script,H1=h1,H2=h2,SUB=sub,BTN=btn,URL=url).items():
                html = html.replace("{{"+k+"}}",v)
            await pg.set_content(html, wait_until="networkidle")
            await pg.wait_for_timeout(600)
            await pg.screenshot(path=f"{name}.png")
        await b.close()
asyncio.run(main())
