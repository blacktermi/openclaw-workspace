# CONFIGURATION DISCORD NOTIFICATIONS

## Mapping Crons → Discord Channels

| Cron | Fréquence | Discord Channel | Channel ID |
|------|-----------|----------------|------------|
| Health Check Serveur | */2h | #🚀┃deploiements | 1485034521949769788 |
| Alerte Stock Bas | */4h | #📦┃stocks | 1485034453431615638 |
| YouTube Sync | */6h | #📹┃youtube | 1485034542111785032 |
| Rapport Quotidien Ops | 8h | #📊┃analytics | 1485034634654781602 |
| Relance Livraisons | 10h,16h | #🚚┃livraisons | 1485034436696473620 |
| Meta Ads Digest | 18h | #📱┃ads-meta | 1485034599456313465 |
| Rapport Hebdo Agency | Lun 9h | #👥┃projets-clients | 1485034654477189200 |
| YouTube SEO Check | Mer 14h | #📹┃youtube | 1485034542111785032 |
| Rapport Mensuel Trésorerie | 1er 9h | #💰┃tresorerie | 1485034471097893076 |
| Scan Sécurité Hebdo | Dim 2h | #🚀┃deploiements | 1485034521949769788 |
| Verification Backup | 7h30 | #🚀┃deploiements | 1485034521949769788 |

## Config Notifications
- **Telegram** : Messages classiques (comme actuellement)
- **Discord** : Messages avec embeds + emojis + ping @Joseph pour les urgences
- **Dual delivery** : Simultané sur les 2 plateformes

Guild ID: 1485030689060552836