# promote-lab-app

L'application promue par [promote-lab](https://github.com/naqa92-portfolio-projects/promote-lab) : une page qui affiche sa version, son environnement, son digest et les notes de sa base.

La CI construit l'image **une seule fois**, refuse de la publier si Grype y trouve une CVE haute ou critique corrigeable, la signe avec cosign, puis propose sa version en intégration dans `promote-lab`. Les migrations du même commit partent avec elle. La CI ne va pas plus loin : staging et la prod se décident là-bas.

Une PR qui porte le label `preview` reçoit son propre environnement, supprimé à sa fermeture avec ses images.

**Documentation : https://naqa92-portfolio-projects.github.io/promote-lab/** · [English](https://naqa92-portfolio-projects.github.io/promote-lab/en/)

```bash
devbox run -- task dev      # http://localhost:8080, avec sa base ; suit le code et le Dockerfile
devbox run -- task test     # sur un PostgreSQL neuf et migré
devbox run -- task compat   # l'image de la prod marche-t-elle avec ces migrations ?
devbox run -- task hash     # après l'ajout d'un fichier dans migrations/sql
devbox run -- task image    # construit et scanne
```
