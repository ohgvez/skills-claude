# Plugin Blender

Gli zip dei plugin stanno in `zip/`. Non e' una skill: non va copiata in `.claude\skills`.

**Sul PC:** chiudi Blender e fai doppio clic su `AGGIORNA-BLENDER.bat`. Scarica le novita' da GitHub e installa in Blender solo i plugin nuovi o cambiati.

- Usa l'ultima versione di Blender in `Program Files`. Se e' altrove, imposta la variabile `BLENDER_EXE`.
- Un plugin tolto da `zip/` resta installato in Blender: va rimosso dalle Preferenze.
- Il repo e' pubblico: qui solo plugin con licenza che permette di ridistribuirli. Per gli altri si mette solo il link ufficiale.

## Elenco

Dal post Instagram https://www.instagram.com/p/DhaFrU0pZxW/ (@arham.animations, letto il 2026-12-27). Il post parla di Blender 5.1; qui installazione e attivazione sono state provate con **Blender 5.2.6 LTS su Linux** (10 su 10, nessun errore). Le funzioni dei plugin non sono state provate una per una, e il `.bat` non e' stato provato su Windows.

| Plugin | A cosa serve | Licenza | Blender min | Zip in `zip/` | Fonte |
|---|---|---|---|---|---|
| AutoCam Free 2.1.1 | Riprese con camera in stile WASD, percorsi e rig | GPL-3.0-or-later | 4.2.0+ | `add-on-autocam-v2.1.1.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/autocam/) |
| Commotion 2.5.0 | Animazioni sfalsate su molti oggetti | GPL-3.0-or-later | 4.4.0+ | `add-on-commotion-v2.5.0.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/commotion/) |
| Light Painter 2.0.0 | Luci dipinte sulla superficie | GPL-3.0-or-later | 4.2.0+ | `add-on-lightpainter-v2.0.0.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/lightpainter/) |
| Gaffer 3.2.10 | Gestione luci e HDRI Poly Haven | GPL-2.0-or-later | 3.4+ | `gaffer-3.2.10-f6633b8.zip` | [sorgente](https://github.com/gregzaal/Gaffer) · [a pagamento, con prova gratuita](https://superhivemarket.com/products/gaffer-light-manager) |
| BagaPie 11.0.12 | Scatter e generatori in Geometry Nodes | GPL-3.0-or-later | 5.0.0+ | `add-on-bagapie-v11.0.12.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/bagapie/) |
| Ucupaint 3.0.2 | Pittura PBR a livelli | GPL-3.0-or-later | 4.2.0+ | `add-on-ucupaint-v3.0.2.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/ucupaint/) |
| ND 2.2.1 | Modellazione hard-surface non distruttiva | GPL-3.0-or-later | 4.2.0+ | `add-on-nd-v2.2.1.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/nd/) |
| Anim Reviewer 1.1.3 | Playblast con scritte per la revisione | GPL-3.0-or-later | 4.2.0+ | `add-on-anim-reviewer-v1.1.3.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/anim-reviewer/) |
| LoopTools 4.7.7 | Cerchio, relax, bridge, flatten sulle mesh | GPL-2.0-or-later | 4.2.0+ | `add-on-looptools-v4.7.7.zip` | [Blender Extensions](https://extensions.blender.org/add-ons/looptools/) |
| Node Wrangler 4.1.0 | Scorciatoie per i nodi | GPL (incluso in Blender) | 5.2 | nessuno: lo attiva `installa.py` | [manuale](https://docs.blender.org/manual/en/latest/addons/node/node_wrangler.html) |

- Gli zip di Blender Extensions sono quelli ufficiali, non modificati (SHA-256 controllato con il catalogo).
- Lo zip di Gaffer e' creato dal sorgente ufficiale (commit `f6633b80e9263607c358a11ae0531c02cc073c6f`), file non modificati, senza la cartella `.github`. L'autore lo vende per finanziarne lo sviluppo: se lo usi, valuta di comprarlo.
- Testi delle licenze in `licenze/`. Il sorgente dei plugin e' dentro gli zip. Anim Reviewer include il font Inter (SIL OFL 1.1) e fontTools (MIT).
