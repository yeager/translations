import json,pathlib
D=pathlib.Path(__file__).parent
s="""
        <h3>Välkommen 🙋🏻‍♀️ 🙋🏻 🙋🏻‍♂️</h3>
        <p>
          <i class="fa-solid fa-puzzle-piece"></i> &nbsp; %(site_name)s arbetar för att skapa en fri, öppen och sammanlänkad plats för att samla och recensera böcker, filmer, musik, spel och poddar. Här kan du hantera dina samlingar, dela dina tankar, upptäcka nytt innehåll och knyta kontakt med andra.
        </p>
        <p>
          <i class="fa-solid fa-globe"></i> &nbsp; Det bästa sättet att logga in på %(site_name)s är med ett konto på en instans i fediversum, ett distribuerat socialt nätverk som omfattar bland annat Mastodon och Pleroma. Om du inte har registrerat dig ännu kan du <a href="https://joinmastodon.org/en/servers" target="_blank">välja en instans i fediversum och registrera dig</a>.
        </p>
        <p>
          <i class="fa-brands fa-bluesky"></i> &nbsp; Ett annat sätt att logga in är med ett Bluesky-konto. Bluesky är ett annat distribuerat socialt nätverk, även kallat ATProto. Om du inte har registrerat dig ännu kan du <a href="https://bsky.app" target="_blank">registrera dig via bsky.app</a>.
        </p>
        <p>
          <i class="fa-solid fa-envelope"></i> &nbsp; Om du inte vill gå med i vare sig fediversum eller Bluesky ännu går det också bra. Du kan skapa ett konto här med din e-postadress och länka det till fediversum och Bluesky i inställningarna när du är redo.
        </p>
        <p>
          <i class="fa-solid fa-circle-question"></i> &nbsp; Om du har frågor eller förslag är du välkommen att kontakta oss via <a href="https://mastodon.social/@neodb">fediversum</a> eller <a href="https://discord.gg/uprvcH8gqD">Discord</a>.
        </p>
        <p>
          <i class="fa-solid fa-door-open"></i> &nbsp; <a href="%(login_url)s">Klicka här</a> för att registrera dig eller logga in.
        </p>
        
"""
s=s.rstrip()+'\n        '
(D/'neodb-multiline.json').write_text(json.dumps({936:s},ensure_ascii=False,indent=2))
