# Historical publication notes

The author identifies March 3–July 16, 2026 as the project development period. The source folder has no `.git` directory or original commit history.

The reconstructed calendar follows weekdays, with Saturday and Sunday entries retained only for the final fourteen days, July 3–16. The dates in `morocco-holidays-2026.csv` are excluded, including exceptional public-administration closures on March 23 and May 29. These closures are used as calendar assumptions for this retrospective presentation.

The number of entries varies between one and eight per included day. Volumes are assigned deterministically for presentation, using the algorithm in `tools/reconstruct_history.py`. They do not measure actual daily work or original commit counts. The resulting GitHub shades reflect these assigned volumes.

Calendar commits are created during publication with historical author and committer timestamps assigned around noon at UTC−03:00. Their messages and CSV entries identify them as reconstructed records.

These records represent the author's stated project period. They do not identify an exact daily engineering task or demonstrate that a commit was originally created on that date. The supplied scene and Siemens archive are the available final source snapshot.

The generator uses the author's GitHub-provided email for attribution. It can resume from a matching partial calendar and stops after completing the documented schedule. The original all-days calendar was replaced with this schedule at the author's request. The previous history is retained in a local backup branch.

## Holiday references

The public-administration holiday list establishes two days each for Eid al-Fitr and Eid al-Adha, one for the Islamic New Year, and May 1 for Labour Day. [Ministry holiday reference](https://www.mmsp.gov.ma/fr/nos-metiers/horaires-de-travail-et-jours-f%C3%A9ri%C3%A9s)

The Ministry of Habous announcement places Eid al-Fitr on March 20, 2026. [Announcement reported by Le Matin](https://lematin.ma/nation/aid-al-fitr-celebre-le-vendredi-20-mars-au-maroc/335924)

The government granted exceptional public-administration leave on March 23. [Morocco government portal](https://maroc.ma/fr/actualites/aid-al-fitr-lundi-23-mars-jour-de-conge-exceptionnel-dans-les-administrations-publiques-et-les)

The government's Eid al-Adha notice identifies May 27 as the holiday and May 29 as an exceptional public-administration closure. [Government announcement](https://www.cg.gov.ma/fr/node/12935)

The Ministry of Habous identifies June 17 as the Islamic New Year. [Ministry announcement](https://www.habous.gov.ma/fr/conseil-sup%C3%A9rieur-du-contr%C3%B4le-des-finances-habous2/6589-le-1er-moharram-du-nouvel-an-de-l%E2%80%99h%C3%A9gire-1448-correspond-au-mercredi-17-juin-minist%C3%A8re.html)
