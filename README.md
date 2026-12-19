# promote-lab-app

L'application promue par [promote-lab](https://github.com/naqa92-portfolio-projects/promote-lab) : une page qui affiche sa version, son environnement et son digest.

La CI construit l'image **une seule fois**, refuse de la publier si Grype y trouve une CVE haute ou critique corrigeable, la signe avec cosign, puis écrit sa version dans l'environnement de dev de `promote-lab`. Elle ne va pas plus loin : staging et la prod se décident là-bas.

**Documentation : https://naqa92-portfolio-projects.github.io/promote-lab/** · [English](https://naqa92-portfolio-projects.github.io/promote-lab/en/)

```bash
devbox run -- task test
devbox run -- task image    # construit et scanne
devbox run -- task run      # http://localhost:8080
```
