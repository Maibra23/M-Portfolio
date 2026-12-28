"""Besöker varje Streamlit app, väcker den om den sover och kontrollerar att den laddar.

Streamlit Community Cloud söver appar efter 12 timmar utan besökare, och en commit
väcker dem inte längre. Ett riktigt besök i en webbläsare räknas däremot som trafik.
Körs av .github/workflows/halla-apparna-vakna.yml. Lägg till eller ta bort appar i APPAR.
"""
import asyncio, sys
from playwright.async_api import async_playwright

APPAR = {
    "Kommunal Finansiell Riskindikator": "https://kommunal-riskindikator-5zebavmumyub25e9rry4oe.streamlit.app/",
    "SHAI": "https://swedish-housing-affordability-indicator-z3rfy4acf9h2nrwfgjifwy.streamlit.app/",
    "Skattekraftspanelen": "https://skattekraftspanelen-corsb67z892mbv82apasgj.streamlit.app/",
    "Överlevnadsanalys": "https://survival-analysis-dashboard.streamlit.app/",
    "Juridikverkstan": "https://juridikverkstan-cb4yutfidhisrozkpzc7wu.streamlit.app/",
    "Redovisningsakademin": "https://redovisningsakademin.streamlit.app/",
    "Ekonomistyrning": "https://ekonomistyrning-bqnmaqfp9z6oeh7pv6zuil.streamlit.app/",
}
VAKNA = "Yes, get this app back up"


async def besok(browser, namn, url):
    sida = await browser.new_page()
    try:
        await sida.goto(url, wait_until="domcontentloaded", timeout=90_000)
        await sida.wait_for_timeout(8_000)
        vackt = False
        knapp = sida.get_by_role("button", name=VAKNA)
        if await knapp.count():
            await knapp.first.click()
            vackt = True
        # Appen körs i en iframe på streamlit.app; vänta tills Streamlits rotelement syns där.
        for _ in range(36):  # upp till sex minuter
            for ram in sida.frames:
                try:
                    if await ram.locator('[data-testid="stApp"]').count():
                        await sida.wait_for_timeout(5_000)
                        if await ram.locator('[data-testid="stException"]').count():
                            return namn, "laddade men visar ett felmeddelande", False
                        return namn, ("väckt och igång" if vackt else "redan igång"), True
                except Exception:
                    pass
            await sida.wait_for_timeout(10_000)
        return namn, "laddade inte inom sex minuter", False
    except Exception as e:
        return namn, f"fel: {str(e)[:120]}", False
    finally:
        await sida.close()


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        resultat = await asyncio.gather(*(besok(browser, n, u) for n, u in APPAR.items()))
        await browser.close()
    ok = True
    for namn, status, lyckad in resultat:
        print(f"{'OK ' if lyckad else 'FEL'}  {namn}: {status}")
        ok &= lyckad
    sys.exit(0 if ok else 1)


asyncio.run(main())
