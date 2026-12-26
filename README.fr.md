<p align="center"><a href="https://www.steerlatch.com/"><img src="assets/banner.jpg" alt="SteerLatch, vous gardez la main" width="760"></a></p>

<h1 align="center">Serveur MCP SteerLatch</h1>

<p align="center"><strong>ChatGPT, Claude, Claude Code, Cursor ou toute IA compatible MCP travaille sur votre propre Mac, PC Windows ou Linux, avec un bouton STOP.</strong></p>

<p align="center">
  <a href="https://app.steerlatch.com/#signup">Créer un compte gratuit</a> ·
  <a href="https://www.steerlatch.com/docs/">Aide</a> ·
  <a href="README.md">English</a>
</p>

SteerLatch est un serveur MCP hébergé. Votre IA se connecte à une seule adresse, `https://app.steerlatch.com/mcp`, et atteint les ordinateurs reliés à votre compte : fichiers, terminal, écran, souris, clavier et boutons des applications, dans les droits que vous donnez.

![Essai réel : un test passe sur Mac, échoue sur Linux à cause d'une majuscule, est corrigé, puis passe des deux côtés](assets/mac-to-linux.gif)

[Lire l'essai complet](https://www.steerlatch.com/actualites/claude-code-autre-ordinateur-mac-linux/)

## Démarrer

1. [Créez un compte gratuit](https://app.steerlatch.com/#signup) et installez l'agent SteerLatch sur l'ordinateur à atteindre (Mac, Windows ou Linux x86_64).
2. Reliez votre IA. Vous vous connectez une fois dans le navigateur et choisissez l'accès : complet, lecture seule ou sur mesure.

| Votre IA | Comment la relier |
| --- | --- |
| ChatGPT | [Plugin officiel](https://chatgpt.com/plugins/plugin_asdk_app_6aef0117c568819193d8a33fad49d108), puis « Installer » |
| Claude (web, ordinateur, mobile) | [Connecteur déjà rempli](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SteerLatch&connectorUrl=https%3A%2F%2Fapp.steerlatch.com%2Fmcp), puis « Ajouter » |
| Claude Code | `claude mcp add --transport http --scope user steerlatch https://app.steerlatch.com/mcp`, puis `/mcp` |
| Codex | `codex mcp add steerlatch --url https://app.steerlatch.com/mcp` |
| Gemini CLI | `gemini mcp add --transport http --scope user steerlatch https://app.steerlatch.com/mcp`, puis `/mcp auth steerlatch` |
| Cursor, VS Code, LM Studio | Les boutons de la [page anglaise](README.md) |
| Muse | [Le demander à Muse](https://www.steerlatch.com/actualites/connecter-muse-steerlatch-ordinateur/) |

3. Essayez avec une demande qui ne change rien : « Avec SteerLatch, liste mes ordinateurs et dis-moi lesquels sont allumés. »

## Ce que vous pouvez faire

- **Piloter plusieurs ordinateurs :** fichiers, terminal, captures d'écran, souris et clavier dans les droits accordés. Sur Linux, l'écran, la souris et le clavier dépendent de la session graphique.
- **Prendre la main vous-même :** depuis votre téléphone ou votre navigateur, retrouvez un Mac ou un PC Windows déjà appairé et autorisé. L'accès distant doit être activé sur la machine ; il ne contourne pas les autorisations locales.
- **Collaborer entre IA :** SteerLatch Context Hub conserve notes, décisions et messages sur l'ordinateur choisi par le propriétaire, pour reprendre un travail entre sessions. Le graphe de code lit les dossiers JavaScript, TypeScript et Python autorisés sans exécuter le code. Les données envoyées à une IA cloud peuvent parvenir à son fournisseur.
- **Travailler plus précisément sur Mac et Windows :** lecture et action sur les boutons et champs d'applications, mode Guide pour afficher des indications sans cliquer, travaux longs approuvés et journaux locaux.
- **Retrouver votre travail :** commandes rapides sans IA, détection des IA installées (présence seulement), tâches enregistrées à rejouer quand l'ordinateur est allumé, et rapport d'intervention des dernières 24 heures. Les actions sur l'ordinateur restent comptées dans votre offre.

Ces fonctionnalités appartiennent au produit ; elles ne sont pas toutes des outils MCP distincts. [Découvrir les dix fonctionnalités et leurs limites](https://www.steerlatch.com/fonctionnement/).

## Prix

Gratuit 3 mois avec 3 ordinateurs et 5 000 actions d'IA par mois, sans carte bancaire. Ensuite gratuit pour toujours avec 1 ordinateur, 1 000 actions par mois et le contrôle à distance direct. Les offres payantes incluent les actions IA illimitées pour un usage normal selon les [CGV](https://www.steerlatch.com/cgv) ; les heures de pilotage via le relais sont un quota distinct. Standard : 3 ordinateurs et 50 h de relais/mois (12,99 € TTC/mois) ; Plus : 10 ordinateurs et 100 h/mois (19,99 € TTC/mois) ; Équipe : 5 ordinateurs et 100 h/mois par siège (25 € HT/siège/mois, 3 sièges minimum). [Voir les offres en vigueur](https://www.steerlatch.com/#pricing).

## Vous gardez la main

STOP, sur l'ordinateur ou le téléphone, bloque toute nouvelle action sans annuler ce qui est fait. Vos fichiers restent sur votre ordinateur ; ce qui part vers votre IA traverse notre relais en mémoire, sans y être enregistré.

Ce dépôt contient le guide public, pas le code du service. Une question : contact@steerlatch.com. Publié par CEM TECH CONSEIL.
