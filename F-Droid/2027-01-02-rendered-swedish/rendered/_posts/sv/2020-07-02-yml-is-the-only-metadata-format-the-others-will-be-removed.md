---
author: F-Droid
layout: post
title: '.yml är det enda metadataformatet – de andra tas bort'
---

I september [meddelade vi]({% post_url 2019-09-11-yaml-metadata %}) att
F-Droids ekosystem går över helt till YAML-format. Det innebär att både det
gamla egna metadataformatet `.txt` och JSON-formatet tas bort helt från alla
verktyg, som _fdroidserver_. Den kommande versionen 2.0 av _fdroidserver_
stöder bara metadatafiler i `.yml`-format.

Nu är det dags att konvertera! Tack vare det hårda arbete som utförts av
[@uniqx](https://chaos.social/@uniq) och andra är det enkelt:

```console
$ fdroid rewritemeta --to yml
```

Formaten `.txt` och `.json` kommer hädanefter bara att finnas i utgåvorna av
_fdroidserver_ 1.1.x.
