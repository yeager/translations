# QOwnNotesAPI-appen för Nextcloud

![QOwnNotesAPI](/img/qownnotesapi.png)

[**QOwnNotesAPI**](https://github.com/pbek/qownnotesapi) kan hantera **åtkomsten** till **anteckningar i papperskorgen**
och **anteckningsversioner** åt dig.

::: tip
Du kan aktivera QOwnNotesAPI direkt i din instans av **Nextcloud** eller **ownCloud** genom att söka efter `qownnotes`
på servern under **Appar**: `https://<din-domän>/settings/apps`.

- [Nextclouds appkatalog](https://apps.nextcloud.com/apps/qownnotesapi)
- [ownClouds appmarknad](https://marketplace.owncloud.com/apps/qownnotesapi)

:::

Anteckningar delas via det API som Nextcloud / ownCloud tillhandahåller. Uppgifter nås direkt via CalDAV.

::: tip
Använd **synkroniseringsklienten** för **Nextcloud** eller **ownCloud** för att **synkronisera dina anteckningar**; anteckningarna är vanliga Markdown-filer.
Du behöver inte uppfinna hjulet på nytt. Det finns också användare som synkroniserar sina anteckningsfiler med andra tjänster,
till exempel Dropbox, Syncthing eller Resilio Sync.
:::

## Vad QOwnNotesAPI gör

- Åtkomst till anteckningar i papperskorgen
- Åtkomst till anteckningsversioner

## Vad QOwnNotesAPI inte gör

- Synkronisering av anteckningar (använd synkroniseringsklienten för ownCloud / Nextcloud)
- Delning av anteckningar (hanteras direkt via API:t för ownCloud / Nextcloud)
- Åtkomst till bilder från [Nextcloud Text](https://github.com/nextcloud/text)
  (det hanteras direkt via Nextclouds API)
