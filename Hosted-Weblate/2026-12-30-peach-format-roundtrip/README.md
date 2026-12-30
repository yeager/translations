# Peach – i18next v4 och pluralöverföring

Peachs Weblate-komponenter använder i18nextv4. Weblates formatdokumentation beskriver stödet på https://docs.weblate.org/en/latest/formats/i18next.html.

verify.py läser den kinesiska källan och de svenska pluralparen med translate-toolkit 3.21.4. De svenska formerna tilldelas motsvarande källenheter och serialiseras i minnet. Efter återläsning stämdes båda formerna av för 220 grupper. Inga andra nycklar fick ändrade värden. Se result.json.

merge-only/ innehåller endast svenska pluralgrupper för catalog och manage. Filerna är partiella och får inte ersätta kompletta översättningsfiler. En eventuell Weblate-sammanslagning behöver verifieras genom återläsning av båda formerna och övriga nycklar.

Detta test verifierar filformatets hantering i translate-toolkit. Weblates aktuella serverbeteende och uppladdning har inte verifierats eftersom API:t tidigare svarade HTTP 429. Ingen uppladdning gjordes.

Kör med translate-toolkit 3.21.4 installerat och python3 verify.py.
