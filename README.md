# KPS-AI-Project

[![CI](https://github.com/jesundma/KPS-AI-Project/actions/workflows/main.yml/badge.svg)](https://github.com/jesundma/KPS-AI-Project/actions/workflows/main.yml)

[![codecov](https://codecov.io/gh/jesundma/KPS-AI-Project/graph/badge.svg?token=YKRBMVYM4I)](https://codecov.io/gh/jesundma/KPS-AI-Project)

## Muutosloki ja julkaisu

Kirjaa muutokset käsin [muutoslokin](CHANGELOG.md) `Julkaisemattomat`-osion
`Ominaisuudet`, `Muutokset` ja `Laadunvarmistus` -otsikoiden alle. Otsikot
lisätään automaattisesti uudelleen jokaisen julkaisun jälkeen.
Päivitä `pyproject.toml`-tiedoston versio ja vie muutokset `main`-haaraan.
Luo ja puske sen jälkeen samaan versioon viittaava tagi, esimerkiksi:

```sh
git tag v0.2.0
git push origin v0.2.0
```

Tagin on osoitettava `main`-haaran uusimpaan commitiin, ja sen version on
vastattava projektin versiota. GitHub Actions siirtää julkaisemattomat muutokset
version alle ja puskee muutoslokin päivityksen `main`-haaraan. Tagin commit ei
sisällä tätä jälkikäteen tehtyä päivitystä. Työnkulku epäonnistuu, jos
julkaisemattomia muutoksia ei ole tai `main` muuttuu ennen päivitystä.
Työnkulku tarvitsee Actionsille kirjoitusoikeuden repositoryyn ja oikeuden
puskea `main`-haaraan.