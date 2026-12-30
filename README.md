# promote-lab-app

L'application promue par [promote-lab](https://github.com/naqa92-portfolio-projects/promote-lab) : une page qui affiche sa version, son environnement, son digest et les notes de sa base.

La CI construit l'image **une seule fois**, refuse de la publier si Grype y trouve une CVE haute ou critique corrigeable, la signe avec cosign, puis propose sa version en staging dans `promote-lab`. Les migrations du même commit partent avec elle. La CI ne va pas plus loin : la prod se décide là-bas.

Une PR qui porte le label `preview` reçoit son propre environnement, supprimé à sa fermeture avec ses images.

**Documentation : https://naqa92-portfolio-projects.github.io/promote-lab/** · [English](https://naqa92-portfolio-projects.github.io/promote-lab/en/)

```bash
devbox run -- task dev      # http://localhost:8080, avec sa base ; suit le code et le Dockerfile
devbox run -- task test     # sur un PostgreSQL neuf et migré
devbox run -- task compat   # l'image de la prod marche-t-elle avec ces migrations ?
devbox run -- task hash     # après l'ajout d'un fichier dans migrations/sql
devbox run -- task image    # construit et scanne
```

## Variante locale avec kind et Tilt

Pour développer au quotidien, `devbox run -- task dev` suffit. Cette variante montre comment essayer du code non poussé dans Kubernetes. Elle utilise un cluster jetable distinct du cluster GitOps de promote-lab. Réserver le nom `promote-dev` et les ports locaux 18080 et 10350 à un seul essai.

Dans un terminal dédié, depuis ce dépôt avec Docker démarré, vérifier que `promote-dev` est libre. En cas d’échec de la création, s’arrêter sans supprimer un cluster existant.

```sh
devdir=$(mktemp -d)
export KUBECONFIG="$devdir/config"
export TILT_DISABLE_ANALYTICS=1
devbox run -- kind get clusters
devbox run -- kind create cluster --name promote-dev --wait 90s
devbox run -- tilt up --stream
```

Attendre que Tilt annonce le pod prêt, puis ouvrir [la page locale](http://localhost:18080/). La première note vient des migrations SQL jouées au démarrage de PostgreSQL. Dans `app/main.py`, ajouter un mot au titre `<h1>`, enregistrer, puis recharger la page une fois Python relancé. Une requête pendant ce redémarrage peut être interrompue. Tilt synchronise le fichier et relance Python dans le conteneur. Annuler la modification et vérifier le retour du titre initial. Le journal Tilt indique la mise à jour en place. Le tableau de bord reste accessible sur [localhost:10350](http://localhost:10350/).

La base jetable accepte uniquement les connexions locales du pod, sans mot de passe. Elle disparaît avec lui. Pour repartir avec un autre schéma, arrêter Tilt, lancer `devbox run -- tilt down` puis relancer Tilt. Pour vérifier la compatibilité des migrations avec la production, utiliser `devbox run -- task compat`.

À la fin, interrompre Tilt avec Ctrl+C puis, dans le même terminal avec le kubeconfig temporaire de cet essai, retirer le cluster et vérifier sa disparition.

```sh
devbox run -- tilt down
devbox run -- kind delete cluster --name promote-dev
devbox run -- kind get clusters
rm -f "${devdir:?}/config"
rmdir "$devdir"
unset KUBECONFIG TILT_DISABLE_ANALYTICS
```
