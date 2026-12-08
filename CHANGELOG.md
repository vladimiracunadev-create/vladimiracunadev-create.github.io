# Changelog

## v2.6.0 — 2026-12-07 — Release de las aplicaciones

- Versión `2.6.0` en `package.json`, `apps/mobile/package.json`, Android (`versionCode 260`) e iOS (`MARKETING_VERSION 2.6.0`, build 260).
- Release en GitHub con APK de depuración, paquete PWA y `SHA256SUMS.txt`, con el contenido vigente (198 PDF). iOS sin binario.

## 2026-12-07 — Carga de la página sin esperar el arranque del service worker

- `service-worker.js`: se activa «navigation preload»; la descarga de la página empieza mientras el service worker arranca. Motivo: en el Chrome del titular la primera carga tardó 34 s, 33 de ellos esperando ese arranque (causa del arranque lento no confirmada). `CACHE_NAME` → v34. El modo sin conexión se mantiene; sin cambios en manifest ni Capacitor.
- Efecto aceptado: la navegación precargada respeta la caché HTTP del navegador (GitHub Pages, 10 minutos), así que un cambio recién publicado puede tardar ese lapso en verse sin recargar.
- `[BACKUP]` (solo local) `assets/backups/2026-12-07/service-worker.js_v5`.
- A pedido del titular, para dejar el árbol sin pendientes: se versionan `assets/icons/vladi_github.jpg` y `.png` (ilustración del titular, aún sin uso en la web); `apps/mobile/package.json` queda sin el bloque `pnpm.onlyBuiltDependencies`, que estaba vacío (cambio de configuración Capacitor preexistente); `tmp/` pasa a `.gitignore`.

## 2026-12-07 — Corrección de nombres y versiones tras revisión del titular

- «Microsistemas · Productivity Suite» pasa a **DevTools Learning Suite** en web, API, README, página 3D, catálogo de traducciones y PDF: el sync anterior solo había cambiado el enlace al repo renombrado.
- Nombres armados desde el slug corregidos (RootCause, PDF Reader, Operational AI Agents, AWS Desktop Studio, AI Dataset Foundry, QEMU/KVM Labs, Pañuelo al Viento, Universal API Orchestrator, entre otros).
- Versiones alineadas con el último release: Empresa Operativa Chile v1.8.0, PDF Reader v0.3.4, AI Evolution Program v0.19.0, Violin Adventure v1.3.0.
- PDF regenerados y los 198 revisados sin los nombres antiguos; inhabilidades y certificado CEIS sin cambios. `service-worker.js` → v33.
- `[BACKUP]` (solo local) `assets/backups/2026-12-07/`: `src_v3_rename/`, `src_v4_names/`, `pdf_v2/`.

## 2026-12-07 — Sincronización completa con los repositorios públicos

### chore(sync): repos nuevos, repositorio renombrado, cifras al día y PDF regenerados

- Cards nuevas (6 idiomas inline y catálogo de 21 locales): `chromeos-file-explorer` v0.1.1 y
  `professional-recruitment-learning-path` (391 clases, 32 bloques).
- `microsistemas` pasó a llamarse `devtools-learning-suite`: se actualizaron enlaces en web, API,
  datos, `llm.txt`, README y scripts. Release v4.0.0, 13 microapps (contadas en `apps/`).
- Cifras verificadas contra los repos: Python Data Science v3.12.0 (se retiró el botón `.exe`, el
  release no publica instalador), GabySQL 850 tests, Operational AI Agents 31 agentes y 93 evals,
  Ciberseguridad 381 clases y 22 partes, Blockchain v0.17.1 (66 clases, 91 prácticas, 572 pruebas),
  Currículum escolar 15.795 clases y 4.152 OA oficiales.
- PDF: se incorporan además RootCause ChromeOS y Linux Inspector, ya presentes en la web.
- Contadores de grupo corregidos: laboratorios 8 → 13 y currículos 13 → 21 (recuento de cards).
- `service-worker.js`: `CACHE_NAME` → `v32-sync-20261207`.
- `llm.txt`: repos nuevos y cifra de objetivos del currículum escolar corregida.
- README del perfil: sin cambios; ya incluía estos repositorios.
- [BACKUP] `assets/backups/2026-12-07/` — PDF, `api/v1`, `index.html`, catálogo de traducciones,
  README del perfil y copia ZIP de `HEAD` 35682d0 (solo local).

## 2026-12-07 — RootCause Linux Inspector en web y API

### feat(web): ficha de `rootcause-linux-inspector` v0.1.0 (alcance acotado a este repo)

- `index.html`: card nueva en el grupo `productos` de `#proyectos`, tras ChromeOS Inspector, con
  `data-min-level="1"` como sus hermanas y contador del grupo 28 → 29 (recontado: 29 cards reales).
  Texto propio en los 6 locales inline (es/en/pt/it/fr/zh), no la plantilla en español.
- La ficha **lleva sus límites consigo en los 6 idiomas**: no es un antivirus ni un EDR (no detecta
  persistencia, integridad de archivos ni superficie de kernel) y declara el estado alfa —
  validación en equipos físicos pendiente, releases publicadas como prerelease, sin paquetes
  nativos (sin `.deb`, sin AppImage, sin binario) y sin firma de artefactos. Convive con las
  ediciones Rust sin presentarse como su par.
- Cifras verificadas contra el repo real, no contra la descripción de GitHub: **3 reglas**
  (`cpu-pressure`, `memory-pressure`, `storage-pressure`), **37 pruebas**, CI en verde con
  **6 jobs** (matriz Python 3.10/3.11/3.12/3.13 + privacidad + coherencia), `SCHEMA_VERSION = '0.1'`,
  cero dependencias, release `v0.1.0` marcada como **prerelease** y licencia Apache-2.0.
- `api/v1/projects.json`: entrada nueva junto a la familia RootCause con los 20 topics del repo,
  `version`, `tests_count`, `landing_url` y `release_url`; `meta.generated_at` → 2026-12-07.
- **Catálogo de traducciones realineado (1018 → 1025 unidades).** El catálogo es posicional: la
  card añade 7 unidades canónicas a partir de `u0362` y sin reindexar, las 21 locales no españolas
  mostraban el texto de la card siguiente. El realineado se hizo **sin red y sin proveedor de
  traducción**: las 1018 unidades previas se remapearon por alineación de contenido (prefijo
  intacto, cola desplazada exactamente 7, ninguna traducción perdida), las 5 locales inline
  (en/pt/it/fr/zh) se sembraron desde el propio `index.html` y las 16 restantes
  (ar, de, el, fa, hi, id, ja, ko, nl, pl, ru, th, tr, uk, vi, zh-TW) llevan texto escrito a mano
  para las unidades nuevas. `source_sha256` recalculado con la misma huella que usa el generador.
- `service-worker.js`: `CACHE_NAME` → `v31-rootcause-linux`, porque precachea `translations.js`
  y el catálogo.

### Qué quedó fuera, y por qué

- **PDFs no regenerados** (en los 22 idiomas): el usuario no autorizó esa pasada. Los PDFs no
  incluyen la edición Linux y además siguen publicando `RootCause Windows v0.11.0` cuando la web
  declara v0.19.0; eso es trabajo propio.
- `scripts/sync-portfolio.py` sin tocar. Conserva dos defectos conocidos: `--limit 50` en la
  línea 219, que le hace ver 48 de 73 repos públicos, y la ausencia de filtro de forks en
  `get_public_repos()`, que arrastraría forks de terceros. Por eso la ficha se añadió a mano y
  **no** con `--apply`.
- Sigue pendiente: la card de macOS con los 6 idiomas en español, `rootcause-web-inspector`
  declarado en v0.1.0 cuando ya va en v0.2.0, y cuatro repos RootCause que el portafolio no lista.

## 2026-12-07 — RootCause ChromeOS Inspector en web y API

### feat(web): ficha de `rootcause-chromeos-inspector` v0.1.0 (alcance acotado a este repo)

- `index.html`: card nueva en el grupo `productos` de `#proyectos`, junto al resto de la familia
  RootCause (tras QR Inspector), con `data-min-level="1"` como sus hermanas. Texto propio en los
  6 locales inline (es/en/pt/it/fr/zh) — no la plantilla en español del inyector automático.
- La ficha **lleva los límites consigo en los 6 idiomas**: no es un antivirus (no detecta malware,
  procesos, red ni kernel — una extensión no tiene acceso a esas superficies), no validado en
  Chromebook físico y no está en la Chrome Web Store. Formato de descripción: emoji primero, sin
  el nombre del repositorio y sin encabezado «Nombre vX.Y.Z — …».
- Cifras verificadas contra el repo real, no contra la descripción de GitHub: 31 pruebas
  (`node --test`, 31 pass / 0 fail), CI en Node 20/22/24 (`matrix.node`), `dependencies` y
  `devDependencies` vacíos, `HISTORY_LIMIT = 100`, `manifest_version: 3` sin permisos de host.
  Release `v0.1.0` con los 3 artefactos (extensión, fuente, `SHA256SUMS.txt`) y licencia Apache-2.0.
- `api/v1/projects.json`: entrada nueva junto a la familia RootCause con los 20 topics del repo,
  `version`, `tests_count`, `landing_url` y `release_url`; `meta.generated_at` → 2026-12-07.
- **Catálogo de traducciones realineado (1011 → 1018 unidades).** El catálogo es posicional
  (`u0000`…): la card añade 7 unidades canónicas en la posición `u0356`, así que sin realinear
  todas las unidades posteriores quedaban corridas y las 21 locales no españolas mostraban el
  texto de la card siguiente (verificado en navegador antes de corregir). Se reindexó preservando
  cada traducción existente; las 7 claves nuevas usan la traducción inline real en
  es/en/pt/it/fr/zh y el fallback español explícito en las 16 restantes.
  Regenerados `data/portfolio-translations.json` e `i18n/translations.js`.
- `scripts/sync-portfolio.py`: `rootcause-chromeos-inspector` registrado en `REPO_GROUPS`
  (`productos`) para que deje de resolverse por heurística.
- `index.html`: el contador del grupo `productos` declaraba 8 con 27 cards reales; corregido a 28
  (la cifra ya estaba desfasada antes de este cambio).
- `service-worker.js`: `CACHE_NAME` → `vladi-portfolio-v30-sync-20261207` (el service worker
  precachea `i18n/translations.js` y `data/portfolio-translations.json`; sin subirlo, una PWA ya
  instalada habría seguido con el catálogo de 1011 unidades contra el `index.html` nuevo, es decir
  justo la corrupción que se acaba de arreglar). Sin cambios en manifest ni Capacitor.
- Puertas: `pnpm test` 136 PASSED / 0 ERRORS y equivalencia i18n 1390 checks en 22 locales;
  `pnpm lint:html` sin salida; `test:functional:i18n` 39 aserciones, overflow 0 a 375 px.

### No hecho en esta sesión (deliberadamente)

- **PDFs no regenerados.** Son 198 PDF en 22 idiomas (9 familias), no 30 en 6; se dejaron fuera por
  costo y porque el usuario pidió decidirlo. Los scripts de PDF (`generate-all-languages.py`,
  `generate-portfolio.py`) **no** se tocaron, así que scripts y PDF siguen coherentes entre sí:
  simplemente ninguno menciona todavía este repo.
- **3 repos nuevos del dry-run sin aplicar**, por estar fuera del alcance encargado:
  `rootcause-linux-inspector`, `chromeos-file-explorer`, `professional-recruitment-learning-path`.
  Tampoco se aplicó el cambio de descripción de `blockchain-learning-path` (570 → 572 pruebas).
- **Version drift pendiente** en `projects.json` (ya reportado el 2026-12-04, sigue abierto):
  `python-data-science-program` (JSON v3.11.0 / README v3.12.0), `microsistemas` (v1.1.0 / v4.0.0),
  `gabysql` (v0.2.0 / v0.1.0).
- Contadores de grupo aún desfasados en `#proyectos`: `laboratorios` declara 8 con 13 reales y
  `curriculos` declara 13 con 20. No se tocaron por quedar fuera del alcance.
- `data/portfolio-translations.json` conserva el `source_sha256` anterior: el catálogo se realineó a
  mano y ese campo lo recalcula el generador, que **no puede correr aquí** (falta `bs4`, y la caché
  de Argos está vacía, lo que obligaría a ~21.000 traducciones automáticas). Nada en el repo lee ese
  campo; la próxima corrida real del generador lo reescribe.
- README del perfil de GitHub: fuera del alcance de esta tarea (repo aparte).

## 2026-12-04 — completado manual del sync

- 4 repos nuevos categorizados en `generate-all-languages.py` (`universal_api`, `applied`, `learning`, `spherex`); sin categoría fallaba la generación de los CV.
- CV de reclutador: con los proyectos nuevos las versiones es/pt/it/fr pasaban a 5 páginas; se ajustó el interlineado en `generate-unified-cv.py` y vuelven a 4.
- PDF de los 16 idiomas adicionales regenerados tras realinear el catálogo de traducciones (1011 unidades). Los PDF de inhabilidades y del certificado CEIS no se tocaron.
- Cards nuevas de `#proyectos` traducidas (el sync las dejaba en español en todos los idiomas).
- `service-worker.js`: `CACHE_NAME` → `vladi-portfolio-v29-sync-20261204`.
- Pendiente de revisión: versiones en `projects.json` que difieren del README de su repo (`python-data-science-program`, `microsistemas`, `gabysql`).
- `[BACKUP]` (solo local) `assets/backups/2026-12-04/`: 198 PDF.

## 2026-12-04

### sync-portfolio (automático — 2026-12-04)

- `api/v1/`: generated_at → 2026-12-04
- Repos nuevos integrados: universal-api-orchestrator, applied-data-analysis-and-assessment-lab, learning-path-datasets, spherex-releases
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 154 PDFs regenerados (7 tipos × 22 idiomas)
- Backup en `assets/backups/2026-12-04/`

## 2026-11-30

### feat(pdf): certificado de experiencia profesional CEIS (9.ª familia, 22 idiomas)

- Fuente: certificado de Fundación CEIS Orientación (Santiago, 30 de noviembre de 2026; periodo 1 de mayo de 2011 a 30 de octubre de 2025).
- Por decisión del titular se publica como **transcripción**: `assets/certificado-experiencia-ceis{sufijo}.pdf` × 22, sin firma, timbre, datos del firmante ni números de identificación, y lo declara en un recuadro. El escaneo firmado **no se versiona ni se publica** (movido a `assets/backups/2026-11-30/`, solo local). Comprobado que ningún PDF contiene los números de identificación ni el nombre del firmante.
- `data/certificado-ceis.json` (texto en 22 idiomas) y `scripts/generate-certificado-experiencia.py`.
- Web: el bloque CEIS de `#experiencia` suma cargo certificado y fechas exactas (todas las vistas), las 12 funciones y las tecnologías (vistas Normal y Profundo) y el botón de descarga; botón también en `#descargas`. No se quitó contenido previo.
- Catálogo realineado (999 unidades); las unidades nuevas usan las traducciones del certificado, no traducción automática.
- API: familia `experience_certificate` en `artifacts.json`, clave `certificate` en `api/v1/i18n/`, y en `experience.json` razón social, cargo certificado, fechas, tecnologías (HTML, CSS) y objeto `certificate`.
- `generate-expanded-locales.py` registra la familia sin regenerarla; `validate.js` espera 198 PDF y nueve familias; conteos en `CLAUDE.md`, `cv-data-api.md` y `llm.txt`.
- `service-worker.js`: `CACHE_NAME` → `vladi-portfolio-v28-certificado-20261130` (sin cambios en manifest ni Capacitor).
- `[BACKUP]` (solo local, `assets/backups/2026-11-30/`): copias `_v1` de los archivos modificados.

## 2026-11-18

### feat(web): sección «Hackatón» — NASA Space Apps 2026 · AstroTrack (SPHEREx) (solo web)

- Nueva sección `#hackathon` en `index.html` y opción «Hackatón» en el menú lateral, visible en las 4 vistas (sin `data-min-level`). Cubre solo la participación propia en el proyecto de equipo (6 personas): acceso a datos IRSA con caché y precálculo, empaquetado (PWA, Tauri, Capacitor, release automático), vista «Descargas», versión única desde la etiqueta, auditoría de coherencia y el repositorio de descargas.
- Fuentes de contexto (solo lectura): `vladimiracunadev-create/spherex-releases` (su README «Mi participación») y `mauriciovalenzuela742/SPHEREX`; las PR citadas se contrastaron con `gh pr list --author`. La auditoría (PR #71) y la PR #82 siguen abiertas, por eso el texto habla de «hallazgos abiertos como issues» y no de un resultado.
- Se declara el alcance: visor, diseño y resto del backend son de otras personas; los instaladores no están firmados ni probados en equipos reales; parte del código se escribió con asistencia de IA (Claude Code) y fue revisada y publicada por el autor; no se presenta como resultado del hackatón.
- Enlaces externos con `target="_blank"` y `rel="noopener noreferrer"`: app web, página de descargas, repositorio del equipo y repositorio de releases. Nombres de tecnologías como fichas `.tool-chips` (en `<code>`, fuera del catálogo).
- Alcance deliberado: solo web. No se agregó a `data/portfolio-i18n.json`, a la API ni a los PDF.
- `data/portfolio-translations.json` + `i18n/translations.js`: realineados (983 unidades). Textos clave y el apartado «Alcance y límites» traducidos a mano en los 16 idiomas sin versión inline; el resto de textos largos usa Argos local, con calidad automática.
- `service-worker.js`: `CACHE_NAME` → `vladi-portfolio-v27-hackathon-20261118`. `llm.txt` menciona la sección.
- `[BACKUP]` (solo local, `assets/backups/2026-11-18/`): `index.html_v2`, `service-worker.js_v2`, `CHANGELOG.md_v2`, catálogo y runtime `_v2` (previos a esta sección).

### feat(pdf): Consulta de inhabilidades para trabajar con menores de edad (8.ª familia, 22 idiomas)

- Nuevo documento del Servicio de Registro Civil e Identificación (consulta del 2026-11-18: sin inhabilidades), tomado de la carpeta local de perfil (`perfil/cv/Consulta_inhabilidades.pdf`).
- `assets/consulta-inhabilidades.pdf` es el **original oficial copiado sin alterar** (verificado byte a byte). Las otras 21 variantes (`consulta-inhabilidades-{sufijo}.pdf`) son traducciones de cortesía que lo declaran en un recuadro y remiten al texto español como prevalente. Los datos del documento se leen del PDF fuente, no se reescriben.
- Nuevo `scripts/generate-consulta-inhabilidades.py`: copia el original y renderiza las 21 traducciones con Chrome/Edge headless (LTR y RTL).
- Web: botón «Consulta de Inhabilidades» en `#descargas` con `data-pdf-link`; los 22 sufijos los resuelve `resolveLocalizedPdfHref` sin tocar `app.js`. Catálogo de traducciones realineado (960 unidades; la etiqueta del botón está traducida a mano en los 21 idiomas).
- API: nueva familia `consulta_inhabilidades` (22 variantes) en `api/v1/artifacts.json`, y clave `inhabilidades` en `api/v1/i18n/*.json` e `index.json`.
- `scripts/generate-expanded-locales.py`: la familia queda registrada (títulos, mapa de artefactos) y excluida del renderizador genérico (`SEPARATE_PDF_KINDS`) para que una regeneración no pise estos PDF.
- `scripts/validate.js`: 154 → 176 PDF públicos y ocho familias. Conteos actualizados en `CLAUDE.md`, `cv-data-api.md` y `llm.txt`.
- `service-worker.js`: `CACHE_NAME` → `vladi-portfolio-v26-inhabilidades-20261118` (sin cambios en manifest ni Capacitor).
- Alcance deliberado: no se actualizaron datos de perfil, experiencia ni proyectos; no se corrió el sync ni se regeneraron otros PDF.
- `[BACKUP]` (solo local, `assets/backups/2026-11-18/`): `index.html`, `api/v1/artifacts.json`, `generate-expanded-locales.py`, `validate.js`, `CLAUDE.md`, `cv-data-api.md`, catálogo de traducciones y su runtime (`_v1`).

## 2026-11-09

### sync-portfolio (automático — 2026-11-09)

- `api/v1/`: generated_at → 2026-11-09
- Repos nuevos integrados: astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 154 PDFs regenerados (7 tipos × 22 idiomas)
- Backup en `assets/backups/2026-11-09/`

### feat(web): sección «Software usado» (solo web) y realineación del sync

- Nueva sección `#software` en `index.html` y opción «Software usado» en el menú lateral: 13 grupos de herramientas por disciplina tomados del Dossier Profesional (noviembre de 2026), en los 6 idiomas inline. Cada grupo declara su tipo de uso (producción, autoría propia, o solo documentado y enseñado). Sin `data-min-level`: se ve en las 4 vistas.
- Alcance deliberado: el inventario de software vive **solo en la web**. No se añadió a `data/portfolio-i18n.json` (por eso no entra a `docs/i18n/` ni a `api/v1/i18n/`), ni a `api/v1/`, ni a los PDFs.
- `styles.css`: clases `.tool-chips` para las fichas (nombres en `<code>`, fuera del catálogo de traducción). `llm.txt` menciona la sección.
- `data/portfolio-translations.json` + `i18n/translations.js`: realineados con el `index.html` actual (959 unidades; las claves `uNNNN` son posicionales y la card de astronomía ya las había desplazado). Se reutilizaron las traducciones existentes por alineación de texto; las unidades nuevas usan semilla inline y Argos local.
- `service-worker.js`: `CACHE_NAME` → `vladi-portfolio-v25-software-20261109` para invalidar la caché PWA (sin cambios en manifest ni Capacitor).
- `scripts/sync-portfolio.py`: `gh repo list --limit 100` → `500`. Con 100 el listado incluía forks y dejaba solo 47 repos públicos propios (hay 65), lo que marcaba como «inexistentes» a RootCause y otros 17 repos.
- `scripts/generate-all-languages.py`: el repo `astronomy` se categoriza en «Cursos» (`PROJECT_GROUPS`, `PROJECT_NAMES`, `PROJECT_STACK`); sin eso fallaba la generación de los CV.
- Hero tag «Nuevo» → Nov 2026 en los 6 idiomas.
- `portfolio-bundle.zip` (53 MB, artefacto generado por `scripts/build-zip.py`) sale del repositorio y de GitHub Pages; sigue en disco y se regenera con `python scripts/build-zip.py`.
- `assets/backups/` completo sale del repositorio y queda **solo en la carpeta local** (`.gitignore`): el repo guarda únicamente archivos vigentes. Con los respaldos versionados el sitio publicado llegó a 350 MB y el despliegue de GitHub Pages agotaba el tiempo en `syncing_files`. Los archivos siguen en disco.
- `[BACKUP] assets/backups/2026-11-09/` — `index.html_v1`, `styles.css_v1`, `service-worker.js_v1`, `llm.txt_v1` (previos a la sección de software) y los 154 PDFs.

## 2026-10-26

### fix(i18n): traducción completa y equivalente para los 22 idiomas

- Añadido `data/portfolio-translations.json` como catálogo reproducible del portafolio canónico: 933 textos y 36 atributos para cada uno de los 21 idiomas traducidos; español permanece como fuente y fallback por clave.
- Corregido `app.js` para aplicar traducciones completas sin abandonar la SPA, conservar idioma/tema/vista en móvil y PWA, actualizar `html.lang` y activar RTL para árabe y persa.
- Regenerados los 22 Markdown y contratos API desde `index.html`; `sources/profile-readme/` permanece separado y no sustituye contenido del sitio.
- Incluidos el catálogo y su runtime en caché PWA, build web y sincronización Capacitor para futuros releases Android/iOS.
- Endurecidos los generadores y validadores para impedir catálogos incompletos, marcadores sin resolver, divergencias de rutas y regresiones entre web, Markdown, API y móvil.
- Evidencia local: `pnpm test` (132 + 1.302 controles), `pnpm test:functional:i18n` (39/39), `pnpm lint`, `pnpm build`, 22 rutas y copias móviles con hashes coincidentes.
- `[BACKUP] assets/backups/2026-10-25/full-translation-v2/` — archivos previos a la regeneración completa.

## 2026-10-25

### fix(i18n): una SPA canónica para web, móvil, PWA y Markdown

- Creado `data/portfolio-i18n.json` como contrato de 22 locales, dirección, sufijos PDF, 16 secciones y cuatro vistas (`recruiter`, `normal`, `deep`, `freelance`).
- Corregido `app.js` para conservar idioma, tema y vista; aplicar fallback por clave a español; sincronizar `html.lang`/`dir`; resolver árabe y persa en RTL; y seleccionar las 154 variantes PDF.
- Las 22 rutas `/i18n/{locale}/` ahora preservan el locale y entregan la misma SPA en lugar de sustituir el portafolio por el README público del perfil.
- `scripts/generate-expanded-locales.py` genera Markdown y API desde las secciones de `index.html`; `sources/profile-readme/` permanece separado y ya no es una fuente del sitio.
- Alineadas las copias PWA/Capacitor, el build, el service worker y ambos scripts `sync-web`; las rutas localizadas y el contrato quedan disponibles en caché offline.
- Corregido overflow horizontal RTL/móvil causado por la posición fuera de pantalla del enlace accesible de salto.
- Añadidos `scripts/validate-i18n.js` y `scripts/functional-i18n-smoke.js`, integrados en GitHub Actions, para equivalencia estructural, persistencia, viewport móvil, RTL y recuperación offline.
- Validación final satisfactoria: `pnpm test` (132 controles base + 1.081 controles i18n), `pnpm lint` (0 errores), `pnpm build`, 39 aserciones funcionales —incluido el ciclo completo del selector de 22 idiomas—, 154 PDF comprobados y 0 candidatos de mojibake.
- Reconciliada la documentación actual y eliminadas listas de locales duplicadas sin alterar entradas históricas del changelog.
- `[BACKUP] assets/backups/2026-10-25/i18n-overhaul-v1/` — fuentes previas de web, PWA, API, rutas, Markdown, generadores, CI, móvil y documentación.

## 2026-10-16

### sync-portfolio (automático — 2026-10-16)

- `api/v1/`: generated_at → 2026-10-16
- Repos nuevos integrados: lifelong-learning-ecosystem, modern-software-engineering-program
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados

### feat(i18n): cobertura integral de 22 idiomas

- Respaldados los 42 PDF públicos previos en `assets/backups/2026-10-16/`, con manifiesto SHA-256.
- Ampliadas las siete familias documentales a 22 idiomas y 154 PDF públicos; todos tienen extracción textual verificable.
- Añadidas 22 páginas localizadas, 22 documentos Markdown y 22 contratos JSON derivados de las traducciones del README principal de GitHub.
- Integrados los idiomas nuevos en selector, detección de navegador, sitemap, PWA, build web, ZIP y copia móvil.
- Actualizados CV Data API, documentación técnica, guías, wiki y fuentes SEO al 16 de octubre de 2026.
- Incorporados Lifelong Learning Ecosystem y Modern Software Engineering Program; retirada la referencia pública al repositorio renombrado.
- Validados 154 PDF, 702 páginas, siete sistemas de escritura, 129 comprobaciones de integridad y lint HTML/Markdown sin errores.

## 2026-10-01

### feat(portfolio): nota de vigencia institucional CEIS

- Incorporada la nota de vigencia y contexto institucional como séptima familia documental, con variantes ES/EN/PT/IT/FR/ZH y un total vigente de 42 PDFs públicos.
- Conservada sin alteraciones la fuente española entregada; las cinco traducciones preservan el alcance, la advertencia de autoría y los enlaces institucionales de verificación.
- La web, `api/v1/artifacts.json`, `llm.txt`, la documentación y los generadores enlazan la nota junto a la carta de recomendación histórica.
- La presentación distingue expresamente que la nota fue emitida por el profesional y no por Fundación CEIS Marista.
- El build web excluye respaldos, documentos por solicitud y descartes internos sin borrar ni mover los originales.
- Caché PWA renovada para distribuir la nueva familia documental y sus rutas multilingües.

### sync-portfolio (automático — 2026-10-01)

- `api/v1/`: generated_at → 2026-10-01
- Repos nuevos integrados: software-engineering-learning-suite
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 36 PDFs regenerados (6 tipos × 6 idiomas)
- Backup en `assets/backups/2026-10-01/`
- `software-engineering-learning-suite` clasificado como currículo técnico en web, API y CV; el generador vuelve a fallar de forma segura ante claves sin categoría.
- Descripciones vigentes sincronizadas para Chilean School Learning Path, Marketing Sales & Growth, PDF Reader v0.3.3 y Architecture & Built Environment.
- `data/resume.json`, metadatos de extracción, `llm.txt` y `sitemap.xml` alineados al 2026-10-01.
- Extracciones textuales ES/EN actualizadas desde los PDFs finales.
- Reparado el mojibake histórico de `docs/BUILD_GUIDE.md` y añadido `scripts/mojibake_probe.py` para prevenir regresiones.
- Caché PWA renovada para distribuir de inmediato la web y los documentos regenerados.

## 2026-09-25

### release: v2.5.0 — portafolio sincronizado, CV y tarjeta profesional

Publicado en <https://github.com/vladimiracunadev-create/vladimiracunadev-create.github.io/releases/tag/v2.5.0>
sobre `main`, con el sitio, el wrapper móvil y los artefactos de descarga alineados en `2.5.0`.

- Portafolio sincronizado con 62 repositorios propios; 36 PDFs vigentes y 12 CV
  ATS/reclutador reclasificados sin la categoría ambigua `Otros`.
- Nueva sección web `#tarjeta`, accesible desde el menú, con frente y reverso
  definitivos, descargas directas y contenido localizado en seis idiomas.
- Fecha visible de referencia: **2026-09-25, 16:52 (America/Santiago)**.
- El enlace Android usa nuevamente el alias estable
  `releases/latest/download/app-debug.apk`, evitando nombres de versión obsoletos.
- Caché PWA renovada a `v18-release-v250` y registro con cache busting propio.
- Versiones sincronizadas: paquete raíz y móvil `2.5.0`; Android
  `versionCode=250` / `versionName=2.5.0`; iOS
  `CURRENT_PROJECT_VERSION=250` / `MARKETING_VERSION=2.5.0`.

| Artefacto | Tamaño | SHA-256 | Qué es |
|---|---:|---|---|
| `portfolio-app-v2.5.0-debug.apk` | 4,84 MB | `b5590253142ee59aaac0ca97347b9d10879831d9f9ff534c416210b09fa49cc3` | APK Android (Capacitor 6), sideload |
| `app-debug.apk` | 4,84 MB | `b5590253142ee59aaac0ca97347b9d10879831d9f9ff534c416210b09fa49cc3` | Mismo binario bajo el alias estable que enlaza el sitio |
| `portfolio-pwa-v2.5.0.zip` | 1,29 MB | `4ab13adb4fbd158895cb709fe31731f5f69a32fe9eaa9cf7181b1db98f00da92` | Bundle web/PWA para hosting estático |
| `SHA256SUMS.txt` | — | — | Checksums verificables de los tres artefactos |

**Verificación de artefactos:** `aapt2 dump badging` confirma Android
`versionCode=250` / `versionName=2.5.0`. El APK contiene 58 archivos web públicos,
incluidos 36 PDFs; su `index.html` conserva la fecha y hora de referencia, el
enlace estable del APK y las dos imágenes corregidas de la tarjeta. Los SHA-256
de ambas imágenes dentro del APK coinciden exactamente con los originales. El
bundle PWA contiene 78 archivos y excluye `backups/`, `no_aplica/` y
`por_solicitud/`.

**Respaldo previo:** `assets/backups/2026-09-25/release-v2.5.0/`.

### sync-portfolio (automático — 2026-09-25)

- `api/v1/`: generated_at → 2026-09-25
- Consulta pública corregida: 62 repositorios propios detectados, excluyendo forks.
- Repos nuevos integrados: codex-skills-toolkit, rootcause-qr-inspector, chilean-school-learning-path, architecture-built-environment-learning-program, pdf-reader-windows-android, universal-payments-engineering-lab, psychometrics-and-assessment-program, rootcause-server, aws-desktop-studio, ai-dataset-foundry, rootcause-blockchain-security, rootcause-bitcoin-defense, decentraland-social-arcade, commerce-operating-system, panuelo-al-viento-cueca-app, qemu-kvm-labs, database-systems-labs, video-transcript-studio, framework-ecosystems-labs
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 36 PDFs regenerados (6 tipos × 6 idiomas)
- Backup en `assets/backups/2026-09-25/`
- Fechas visibles y versiones principales sincronizadas en los seis idiomas.
- Portafolios PDF saneados contra emojis/símbolos sin glifo y revisados visualmente.

### fix(portfolio): categorías explícitas, tarjeta y vigencia horaria

- Se eliminó la categoría ambigua `Otros` de los CV ATS y de reclutador: los
  61 proyectos quedan clasificados explícitamente en productos, laboratorios,
  IA aplicada, currículos técnicos o computación científica y educativa.
- El generador de CV ahora falla si un proyecto nuevo no tiene categoría, para
  impedir que futuras sincronizaciones vuelvan a publicar una agrupación vaga.
- Los 12 CV ATS/reclutador se regeneraron en seis idiomas y muestran fecha,
  hora y zona horaria de vigencia (`America/Santiago`).
- La web incorpora `#tarjeta`, con opción propia en el menú, frente y reverso
  de la tarjeta profesional, enlaces de descarga y texto en seis idiomas.
- La fecha de referencia de la web incluye hora y zona horaria; el sincronizador
  queda preparado para renovarla automáticamente en cada actualización.
- El app shell PWA incluye ambas imágenes y renueva su caché a `v16` para
  distribuir el reverso definitivo con el resumen de servicios.
- Respaldo previo de los 12 CV en
  `assets/backups/2026-09-25/classification-card-fix/`.

## 2026-08-27

### feat(seo): tarjetas Open Graph — el sitio declaraba summary_large_image sin imagen

`index.html` y la pagina de servicio declaraban `twitter:card = summary_large_image` pero el
sitio no publicaba ninguna imagen: al compartir un enlace en LinkedIn, X, Slack o WhatsApp
salia la tarjeta vacia, con el titulo colgando sobre un rectangulo gris.

`scripts/generate-og-image.py` genera las dos tarjetas de 1200x630 con **los mismos tokens de
color que `:root` en `styles.css`** (fondo `#0b0d10`, acento `#70a5ff`, las manchas radiales del
body y el avatar en circulo con su aro de acento), de modo que la vista previa se lee como el
portafolio y no como un enlace generico:

- `assets/og/og-home.png` — portada.
- `assets/og/og-auditoria-codigo-ia.png` — /servicios/auditoria-codigo-ia/.

Ambas paginas declaran `og:image`, `og:image:type`, `og:image:width`, `og:image:height`,
`og:image:alt` y `twitter:image` / `twitter:image:alt`, **con URL absoluta**: los crawlers de
las redes no resuelven rutas relativas.

Las imagenes son artefactos generados, no dibujos a mano: si cambia el titular de una pagina hay
que actualizar su entrada en `CARDS` y volver a correr el script. Queda anotado en `CLAUDE.md`.

No hizo falta tocar el empaquetado: `assets/` ya entra completo en `build.js` y en
`build-zip.py`. Tampoco entran al app shell del service worker — las consumen crawlers, no el
navegador de la persona, y son 96 KB cada una.

### feat(servicios): auditoria de codigo generado por IA — linea profesional nueva con pagina propia

Se incorpora una linea profesional que hasta ahora no existia en el sitio: **auditoria,
verificacion y recuperacion de software generado por IA** (`AI Code Assurance & Remediation`).

Vive en pagina propia con ruta semantica, **en los 6 idiomas** como el resto del sitio:
`servicios/auditoria-codigo-ia/index.html` → `/servicios/auditoria-codigo-ia/`.

Diez secciones: hero, la brecha de verificacion, riesgos del codigo generado por IA, los 4
servicios comerciales (verificacion funcional, auditoria tecnica, limpieza y recuperacion,
gobernanza de IA), las 8 especialidades presentadas como capacidades complementarias de una
misma oferta, tipos de proyectos, metodologia de 7 etapas, entregables, modalidades de
contratacion, FAQ y formulario de contacto.

**Puntos de entrada en la portada** (`index.html`), todos sin `data-min-level` para que se vean
en las 4 vistas: enlace en la navegacion lateral, boton en el hero, seccion `#auditoria-ia`
antes de `#productos`, tarjeta en `#servicios` y enlace en el footer.

**El formulario no usa servicios de terceros.** `audit-form.js` valida en cliente y compone un
`mailto:` que envia el propio cliente de correo de la persona; asi la CSP sigue sin permitir
hosts externos y ningun dato del visitante sale hacia un proveedor. Los tres campos de opcion
son grupos de radios y no `<select>`, porque un `<option>` no admite los seis `<span data-XX>`
del sistema de idiomas. El formulario **no pide contrasenas, tokens, claves ni credenciales**, y
la pagina lo advierte antes del primer campo.

**Lo que la pagina no afirma:** no hay certificaciones, clientes, testimonios, logotipos,
premios, estadisticas ni precios, y la FAQ dice de forma explicita que ninguna auditoria honesta
detecta el 100 % de las vulnerabilidades — lo que se entrega es cobertura declarada.

SEO: `title`, `description`, `canonical`, Open Graph, Twitter Cards y JSON-LD con `Person`,
`ProfessionalService` (con `hasOfferCatalog`), `BreadcrumbList` y `FAQPage`. La URL entra en
`sitemap.xml` (prioridad 0.9), en `scripts/generate-seo.js`, en `llm.txt` y en el app shell del
service worker (`CACHE_NAME` a `v14`). En la API JSON: `site_pages` en `meta.json` y
`service_lines` en `profile.json`, con los 4 servicios y las 8 especialidades como datos
reutilizables.

Tambien entra en `scripts/build.js` (`DIRS_TO_COPY`), en `scripts/build-zip.py`
(`DIRS_INCLUDE`) y en el `lint:html` de `package.json`.

Detalle completo de decisiones, verificaciones y pendientes en `docs/AI_CODE_ASSURANCE.md`.

### fix(content): la trayectoria queda declarada en 16+ anos en todo el sitio

El sitio venia diciendo tres cosas distintas: `14+ anos` en el hero, la meta description y la
seccion `#roles`; `16 anos` en `api/v1/profile.json`; y `16+ years` en `llm.txt`. La pagina de
servicio nueva llego a decir `mas de 20`. **Ahora la trayectoria es 16+ en todos los puntos de
lectura**, en los 6 idiomas:

- `index.html`: 16 cadenas — `meta description`, `og:description`, el parrafo del hero, el
  resumen de `#roles` y el bullet de modernizacion de legacy.
- `servicios/auditoria-codigo-ia/index.html`: las 6 variantes del parrafo "por que la
  experiencia tradicional importa ahora".
- `README.md` y el `summary` de `api/v1/profile.json`.

**Se conservan a proposito los dos "14+" que van entre parentesis**, en `llm.txt` y en el mismo
`summary` de `profile.json`: no son la trayectoria, son la permanencia en Fundacion CEIS
Maristas (2011-2025), que es exactamente lo que declaran los CV en PDF (`14 years of core
experience at Fundacion CEIS Maristas`). Cambiarlos a 16 volveria falsa esa cifra.

Los generadores de PDF no se tocaron: `generate-portfolio.py` ya declaraba `16+ years` de
trayectoria, y sus otras menciones a 14 son la misma permanencia en CEIS.

### feat(ui): vista, idioma y tema suben del pie del sidebar al tope del contenido

Los tres controles vivian en `.sidebar__controls`, al final de la columna de 19rem. En
escritorio quedaban bajo el pliegue y en movil obligaban a abrir el drawer para cambiar de
vista, idioma o tema. Ahora encabezan la columna de contenido, que es donde se aplican.

- `index.html`: el bloque de controles sale de `.sidebar__inner` y entra en `.shell__main`,
  justo antes de `<main id="contenido">`. **Los ids y los `data-*` son los mismos**
  (`#selectLang`, `#btnTheme`, `#themeIcon`, `[data-view-btn]`), asi que `app.js` no se toco.
- `styles.css`: `.content-controls` nueva. En escritorio (>=1024px) la barra es `sticky` en el
  tope; en movil es estatica, porque envuelta en dos filas se comeria un cuarto del viewport.
  Bajo 720px se comprimen los chips: la barra pasa de 219px a 156px de alto en 375px.
- Los iconos de redes pasan a ser el ultimo bloque del sidebar y heredan el `margin-top: auto`
  que antes empujaba los controles al pie.
- Se retiraron `.sidebar__controls` y las reglas `.sidebar .views` / `.settings` / `.chip` /
  `.views__label` / `.views__group` / `.lang-select`, que quedaron sin elemento al que
  aplicarse. Ninguna otra pagina las usaba.

Verificado en navegador: cambio de vista, de idioma (incluida la reescritura de los `href` de
los PDF por idioma) y de tema siguen funcionando; sin scroll horizontal a 375px ni a 1280px.

## 2026-08-20

### refactor(cv): los proyectos, agrupados por categoria — el CV bajo de 8 a 4 paginas

La lista plana de 42 proyectos, cada uno con su descripcion larga y su URL, se habia comido el
curriculum. En el resto de los documentos da igual que sea extensa; en el CV el espacio es critico.

Ahora los CV agrupan los proyectos en las **5 familias del README del perfil de GitHub** —
productos con distribucion real, laboratorios de ingenieria, IA aplicada, curriculos tecnicos y
computacion cientifica— con el stack de cada uno entre parentesis, y **enlazan a GitHub y GitLab**
para quien quiera estudiarlos. Las 4 ediciones de RootCause van **diferenciadas** (Windows Rust/ETW ·
Mobile Flutter · macOS Rust · Web MV3), no colapsadas en un "RootCause x4" como en el diagrama.

| Documento | Antes | Ahora |
|---|---|---|
| CV Reclutador (x6 idiomas) | 8 paginas · 42 KB | **4 paginas** · 16 KB |
| CV ATS (x6 idiomas) | 4 paginas · 25 KB | **2 paginas** · 7 KB |

La pagina del reclutador cabe entera en una hoja: resumen, experiencia, trayectoria previa,
proyectos y formacion reciente.

**La distribucion no se toco.** Verificado comparando el texto extraido contra el PDF anterior:
siguen presentes la cabecera navy, la barra lateral, RESUMEN, SKILLS, EXPERIENCIA, TRAYECTORIA
PREVIA, PROYECTOS, EDUCACION, IDIOMAS, la pagina de transicion ATS y el bloque de contacto. Lo unico
que cambia de forma es la seccion de proyectos.

**Ningun proyecto se perdio:** los 42 siguen nombrados, verificado sobre el PDF generado
(41 nombres unicos — Proyectos AWS aparece dos veces, GitHub y GitLab).

`projects_rec` y `projects_ats` **no se tocaron**: siguen siendo el inventario que alimenta
`sync-portfolio.py`, y `projects_rec` la consume la hoja de vida. La agrupacion se deriva de
`projects_ats`, y una clave que no este categorizada **cae en el grupo «Otros» en vez de
desaparecer**. Regla documentada en `CLAUDE.md`.

[BACKUP] `assets/backups/2026-08-19/cv-reclutador*_v3.pdf` — antes de agrupar los proyectos
[BACKUP] `assets/backups/2026-08-19/cv-ats*_v3.pdf` — antes de agrupar los proyectos

### feat(content): el logro de ciberseguridad, propagado a web, CV, portafolio y API

La subseccion de ciberseguridad de la Declaracion de Logros se integra ahora en el resto del
sistema, en los 6 idiomas:

- **CV reclutador y CV ATS** (`generate-all-languages.py`): punto nuevo de seguridad en la
  experiencia CEIS Maristas — analisis forense de ataques, revision sistematica de logs
  Apache/PHP para detectar actividad anomala de IP desconocidas, endurecimiento con OWASP ZAP,
  pruebas de carga con JMeter y la charla institucional posterior a la formacion en pandemia.
  `OWASP ZAP` sumado a la linea de tecnologias y a la categoria Calidad/Seguridad.
- **Portafolio** (`generate-portfolio.py`): linea de seguridad en la experiencia principal y
  `OWASP ZAP` en el stack.
- **Hoja de vida**: lo hereda automaticamente — reutiliza las traducciones de
  `generate-all-languages.py`, que era el objetivo de haberla construido asi.
- **Web** (`index.html`): frase de seguridad en el parrafo de CEIS Maristas, visible ya en la
  vista Reclutador, mas 4 bullets de detalle desde la vista Normal; pills `OWASP ZAP`, `JMeter`
  y `Forense` en la tarjeta de Bateria Online.
- **API**: 4 highlights nuevos y 2 tecnologias en la entrada CEIS de `experience.json`;
  4 items en `security`, 1 en `testing` y el curso de ciberseguridad en `certifications` de
  `skills.json`.
- **`llm.txt`**: capacidad de seguridad aplicada en produccion; el conteo de PDFs pasa de
  "30+" a 36, que es el numero real.

**Arreglo del apellido en los PDF chinos restantes.** Quedaba pendiente de la sesion anterior:
`cv-ats-chinese`, `cv-reclutador-chinese` y `portafolio-chinese` escribian "Acua" porque la
fuente CID no tiene glifo para la enye. Se aplico el mismo envoltorio a
`generate-unified-cv.py` y `generate-portfolio.py`, ademas de dibujar el nombre y la linea de
contacto de la cabecera en canvas siempre con Helvetica. **Los 6 PDF chinos rinden ahora el
apellido correcto y ninguno tiene cuadros negros.**

24 PDFs regenerados y verificados: los 24 contienen el contenido nuevo.
`validate.js` 57 pasadas / 0 errores, `html-validate` limpio, los 6 JSON de la API parsean.

[BACKUP] `assets/backups/2026-08-19/cv-ats*_v2.pdf` — antes del punto de seguridad
[BACKUP] `assets/backups/2026-08-19/cv-reclutador*_v2.pdf` — antes del punto de seguridad
[BACKUP] `assets/backups/2026-08-19/portafolio*_v2.pdf` — antes del punto de seguridad
[BACKUP] `assets/backups/2026-08-19/index.html_v2` — antes de los bullets de seguridad
[BACKUP] `assets/backups/2026-08-19/experience.json_v1`, `skills.json_v1` — antes de la API

## 2026-08-19

### feat(docs): ciberseguridad en la Declaración de Logros — y el chino que salía en cuadraditos

**Lo pedido:** integrar en la Declaración de Logros, en los 6 idiomas, las labores de
ciberseguridad de los 14 años en CEIS Maristas, **sin tocar nada de lo ya existente, ni las
fechas**. Se agregó una subsección nueva al final de la sección 3, «Seguridad, análisis forense y
resiliencia del servidor», con cinco puntos: formación en ciberseguridad durante la pandemia y
posterior charla institucional · análisis forense de ataques al servidor en más de una ocasión ·
gestión y revisión sistemática de logs del servidor y del entorno PHP con doble propósito (depurar
código y detectar actividad anómala de IP desconocidas) · endurecimiento del sistema con pruebas
OWASP ZAP · pruebas de carga con Apache JMeter. Se sumó también una fila a la tabla de
competencias: «Seguridad y análisis forense».

**Control de no-regresión:** se comparó el texto extraído del PDF anterior contra el nuevo, en los
5 idiomas latinos. **0 líneas eliminadas o modificadas**, solo 14-16 líneas nuevas por idioma. La
fecha de emisión (13 de marzo de 2026), la numeración de secciones, la referencia externa y el
bloque de firma quedan idénticos. El documento pasa de 3 a 4 páginas.

**Bug encontrado al verificar (preexistente, no introducido aquí):** el PDF **en chino** de la
Declaración de Logros y de la Carta de Recomendación tenía **todo el texto chino en cuadros
negros** — 1537 y 453 cajas respectivamente, 0 caracteres CJK reales. Esos dos scripts nunca
registraban la fuente CID. Ambos documentos llevaban publicados así. Corregido con autorización
explícita del usuario.

**Segundo bug, más silencioso:** al registrar `STSong-Light` el chino se lee, pero esa fuente CID
**no tiene glifo para «ñ»**: el apellido se imprimía «Acuña» → **«Acua»**, y el espaciado latino
salía descuadrado («V ladimir», «Fundació n»). Afectaba a **todos** los PDF en chino, incluidos los
que parecían sanos. Solución: `paragraph_factory(lang)` envuelve los tramos no-CJK en
`<font name="Helvetica">` respetando las etiquetas de marcado, de modo que el chino usa la fuente
CID y el texto latino Helvetica. Aplicado a declaración, carta y hoja de vida. El pie de página de
la hoja de vida se dibuja en canvas, fuera de los párrafos: se dibuja en dos tramos por el mismo
motivo.

**Tercer ajuste del chino:** el texto CJK justificado estiraba el único espacio de la línea y abría
huecos enormes. En `zh` los estilos con `TA_JUSTIFY` pasan a `TA_LEFT`.

**Pendiente reportado:** `cv-ats-chinese.pdf`, `cv-reclutador-chinese.pdf` y
`portafolio-chinese.pdf` siguen escribiendo «Acua» — mismo bug, otros generadores
(`generate-all-languages.py`, `generate-unified-cv.py`, `generate-portfolio.py`), fuera del alcance
autorizado en esta sesión.

Verificación del chino: 0 cajas y CJK real en los 6 documentos (413-1658 caracteres según el
documento). Las 5 variantes no chinas de la Carta quedan **byte-idénticas en contenido**.

[BACKUP] `assets/backups/2026-08-19/declaracion-logros-validacion*_v2.pdf` — antes de la subsección de ciberseguridad
[BACKUP] `assets/backups/2026-08-19/carta-recomendacion_sin_firma*_v2.pdf` — antes del arreglo de fuente CJK

### feat(docs): hoja de vida genérica en los 6 idiomas, descargable desde la web

Origen: un aviso pedía «envía tu hoja de vida» para un cargo cuyo nombre no era familiar
(«Gestor(a) de Experiencia»). El portafolio tenía CV ATS, CV reclutador, portafolio, carta y
declaración de logros — pero ninguna **hoja de vida genérica**: el documento clásico, completo y
**no dirigido a un cargo específico**, que sirve para cualquier proceso sin importar cómo se
llame el puesto. Ese es el hueco que cierra este documento.

**Nuevo generador:** `scripts/generate-hoja-de-vida.py` → `assets/hoja-de-vida{suffix}.pdf` × 6
(ES · EN · PT · IT · FR · ZH). El nombre del archivo es el mismo en los 6 idiomas —
`hoja-de-vida` — y solo cambia el sufijo de idioma, como el resto de la suite.

El script **no duplica contenido**: importa `generate-all-languages.py` vía `importlib` y reutiliza
los bloques ya traducidos (resumen, funciones, métricas, competencias, títulos, trayectoria previa,
proyectos, formación reciente). Solo las etiquetas propias de este documento viven en el script
nuevo. Si mañana cambia una métrica en el CV, la hoja de vida la hereda al regenerar.

**Contenido del PDF** (3 páginas ES/EN/PT/IT/FR, 2 en ZH): datos personales · perfil profesional ·
experiencia CEIS Maristas 2011-2025 con funciones y logros verificados · trayectoria previa ·
formación académica · competencias técnicas · idiomas · los 41 proyectos del portafolio en rejilla
a dos columnas · formación reciente · referencias y documentos de respaldo con enlace a la carta
de recomendación y a la declaración de logros. Encabezado con banda navy y pie con numeración de
página, alineado con la estética del resto de la suite. En chino se registra `STSong-Light` y se
eliminan las marcas `<b>` (los CID no tienen versión negrita).

**Dato que NO se inventó:** de los empleos anteriores a 2011 el repositorio solo conserva empresa y
años, no los cargos. La sección «Trayectoria previa» los lista tal cual, en síntesis, sin
atribuir puestos. Del último jefe directo se publica nombre y empresa, con el contacto «a
solicitud» (el sitio ya publica su teléfono; el PDF no lo repite).

**Integración:** botón de descarga en el Centro de descargas de `index.html` con los 6
`data-pdf-{lang}` (el selector de idioma lo enruta como al resto), nota explicativa en 6 idiomas,
entrada `hoja_de_vida` en `api/v1/artifacts.json` con sus 6 variantes, y referencias en `llm.txt`,
`cv-data-api.md`, `README.md` y `CLAUDE.md`.

`pnpm test` en verde. Total de PDFs públicos: 30 → **36**.

[BACKUP] `assets/backups/2026-08-19/index.html_v1` — antes de agregar el botón de descarga
[BACKUP] `assets/backups/2026-08-19/artifacts.json_v1` — antes de agregar el artefacto hoja_de_vida
[BACKUP] `assets/backups/2026-08-19/llm.txt_v1` — antes de listar la hoja de vida
[BACKUP] `assets/backups/2026-08-19/cv-data-api.md_v1` — antes de agregar la tabla de enlaces

### sync-portfolio (automático — 2026-08-19)

- `api/v1/`: generated_at → 2026-08-19
- Repos nuevos integrados: education-pedagogy-learning-sciences-program, marketing-sales-growth-evolution-program, guitarra-adventure, agentic-plugins-toolkit, operational-ai-agents, empresa-operativa-chile, rootcause-macos-inspector
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 30 PDFs regenerados (5 tipos × 6 idiomas)
- Backup en `assets/backups/2026-08-19/`

## 2026-08-14 — Rediseño de distribución

### release: v2.4.0 — APK + bundle PWA

Publicado en <https://github.com/vladimiracunadev-create/vladimiracunadev-create.github.io/releases/tag/v2.4.0>
sobre `main` con Pages y CI en verde.

| Artefacto | Tamaño | Qué es |
|---|---|---|
| `portfolio-app-v2.4.0-debug.apk` | 4,57 MB | APK Android (Capacitor 6), sideload |
| `app-debug.apk` | 4,57 MB | Mismo binario, **nombre estable que enlaza el sitio** |
| `portfolio-pwa-v2.4.0.zip` | 0,53 MB | Bundle web/PWA para hosting estático |
| `SHA256SUMS.txt` | — | Checksums |

**Bug encontrado al publicar:** el botón «Descargar APK» del sitio apunta a
`releases/latest/download/app-debug.apk` (`app.js:416`), pero los releases publicaban el asset
**solo** con el nombre versionado (`portfolio-app-v2.3.0-debug.apk`). Comprobado con `curl`: ese
enlace devolvía **HTTP 404** — la descarga del APK llevaba rota desde v2.3.0. Este release sube
el binario con **ambos nombres**. _Convención a partir de ahora: todo release debe incluir el
alias `app-debug.apk` o el botón del sitio se rompe._

**Verificación del artefacto** — un build en verde no prueba un APK correcto, así que se abrió el
binario: 48 archivos en `assets/public` con los 30 PDFs, `index.html` de 338 KB con el shell
nuevo (`class="shell"`, `class="sidebar"`, `social-icons`, `icon-sprite`), los 6 iconos nuevos,
y **sin** `backups/`, `no_aplica/` ni `por_solicitud/`. `aapt2 dump badging` confirma
`versionCode=240` / `versionName=2.4.0`, y `aapt2 dump xmltree` que el icono adaptativo apunta a
`mipmap/ic_launcher_background` y no al blanco de plantilla.

**Desbloqueo del build:** `cap sync android` fallaba con
`This project is configured to use 11.0.0 of pnpm. Your current pnpm is v11.2.2`. El pin de
`apps/mobile/package.json` pasa a 11.2.2. El de la raíz **no se toca**: el CI está en verde con
11.0.0 y `pnpm/action-setup` lo lee de ahí.

### feat(brand): icono propio para app y PWA — Android usaba el de plantilla

Hasta ahora la identidad del icono estaba a medias y en Android directamente no existía:

- **Web/PWA:** una «A» genérica en `icon.svg`, y el manifest declaraba **solo SVG**. Chrome en
  Android exige PNG de 192 y 512 para ofrecer la instalación, e iOS ignora un SVG en
  `apple-touch-icon`.
- **Android:** `mipmap-*/ic_launcher*.png` seguían siendo **el icono de plantilla de Android
  Studio** —el robot verde sobre `#FFFFFF`—, nunca personalizado desde que se creó el wrapper.

Nuevo mark: monograma **VA** en tinta `#0B0D10` sobre degradado `#3B82F6 → #2DD4BF` (el
`theme_color` del manifest), coherente con la familia de iconos previa y con el sidebar.

- `scripts/generate-icons.py` genera **el set completo desde una sola definición** (Pillow, sin
  dependencias de rasterizado SVG): 4 archivos web + 20 de Android.
- Web: `icon-192.png`, `icon-512.png`, `icon-maskable-512.png` y `apple-touch-icon.png` (180px,
  opaco — iOS aplica su propia máscara y no admite transparencia).
- Android: `ic_launcher` y `ic_launcher_round` legacy en 5 densidades, más las dos capas del
  icono adaptativo (`_background` a sangre, `_foreground` con el glifo).
- El glifo del `_foreground` se verificó contra el **círculo seguro de 66/108** que garantiza
  Android: diagonal 209px sobre 264px de zona segura (**79% de ocupación**), simulando los
  recortes a 108/108, 72/108 y 66/108.
- `icon.svg` y `favicon.svg` reescritos con el monograma **trazado como `path`**, no como
  `<text>`: un `<text>` dependería de que la fuente exista en el dispositivo.

Caché del service worker a `v13-icono-va` y los cuatro PNG añadidos al `APP_SHELL`.

### fix(ui): el escalón real del «Modo inteligente» — la tarjeta iba 48px más abajo

La entrega anterior atacó el desplazamiento al cargar, pero el «salto» que se reportaba era
otro y seguía ahí: **la primera tarjeta del Centro de descargas no alineaba con sus hermanas**.

`.app-download` es la única de la fila con `display: flex` y `justify-content: center`; las otras
dos son `display: block`. Medido en la fila desplegada:

| Tarjeta | Etiqueta respecto al borde superior |
|---|---|
| «Modo inteligente» | **65px** |
| «Selección manual» | 17px |
| «Artefactos públicos» | 17px |

48px de desfase, visible como un escalón entre las tres. Es de origen, no lo introdujo el
rediseño. La rejilla ya iguala las alturas, así que centrar en vertical no aportaba nada:
`justify-content: flex-start` deja las tres etiquetas a 17px (**desfase 0**).

Además, `#smartDownloadActions` pasa de `align-content: center` a `flex-start`: con la tarjeta ya
alineada arriba, centrar dejaba el skeleton a media altura y el primer botón aparecía 28px más
arriba al sustituirlo. Medido tras el cambio: **0px**.

### fix(ui): el salto de carga del «Modo inteligente» en el Centro de descargas

Reportado como «siempre ha habido un salto ahí». Dos defectos en la misma tarjeta.

**El salto.** `#smartDownloadActions` arranca con un `.skeleton-btn` de 44px y, al detectar la
plataforma, `initAppDownloads()` lo sustituye por los botones reales. En Windows son **dos**, que
en una tarjeta de 351px envuelven a dos filas: **104px**. Como `.app-download` es un flex column
con `justify-content: center`, esos 57px de más empujaban el icono y el título hacia arriba. La
altura de la tarjeta no cambiaba —la rejilla la estira a la más alta—, por eso el salto era
interno y no un reflow de la página.

- Se reserva la altura del caso más alto (`min-height: 6.5rem`) con `align-content: center`.
- Los botones pasan a ancho completo, para que su número de filas sea predecible en los 6
  idiomas. El francés («Télécharger l'APK (Émulateur)») es el que más alarga y sigue cabiendo.
- Medido antes/después de la detección: desplazamiento **0px** a 1900px y a 375px.

**Rompía los 6 idiomas.** `notice.textContent = "Plataforma detectada: Windows"` borraba los seis
`<span data-XX>` del aviso, y los botones se generaban con literales en español. En inglés,
francés, italiano, portugués o chino la tarjeta mostraba texto en español.

- Nuevo helper `i18n(dict)` que emite los seis `<span data-XX>` que espera `styles.css`, más los
  diccionarios `DL_LABELS`, `platformNotice()` y `UNKNOWN_NOTICE`.
- Al emitir los seis idiomas de golpe, el cambio de idioma en caliente sigue funcionando sin
  volver a ejecutar la detección: lo resuelve el CSS, como en el resto del sitio.
- Verificado en es/en/fr/zh: exactamente **un** span visible por botón y por aviso.

Caché del service worker a `v12-smart-download`.

### fix(ui): franja vacía de 156px sobre el sidebar cuando `styles.css` no llegaba a tiempo

Reportado como «al subir el scroll a la parte superior aparece una zona vacía o como salto».

El sprite `<svg class="icon-sprite">` se apoyaba **solo en CSS** para no verse
(`.icon-sprite { display: none }`). Un `<svg>` sin atributos de dimensión mide **300×150 por
defecto**, así que en cuanto la hoja de estilos llegaba tarde, cacheada o servida por el service
worker en su versión anterior, esa caja se pintaba encima de todo y empujaba `.shell` —sidebar
incluido— 156px hacia abajo.

Reproducido borrando la regla `.icon-sprite` del CSSOM en la página desplegada: `shellY` y
`sidebarY` saltaban de `0` a `156`. Tras el arreglo, el mismo experimento deja ambos en `0`.

- `width="0" height="0"` como **atributos de presentación** en el `<svg>`. No son estilos en
  línea, así que la CSP los admite, y no dependen de que `styles.css` haya cargado.
- El sprite se mueve al **final del `<body>`**: con dimensión 0 sigue siendo un elemento inline
  que puede generar una caja de línea, y al final del documento esa caja no puede abrir hueco
  arriba. Verificado que los 12 `<use>` siguen resolviendo pese a referenciar `<symbol>`
  declarados después.
- `.icon-sprite { display: none }` se mantiene como segunda barrera.
- Caché del service worker a `v11-sprite-fix`, para que quien tuviera el `styles.css` anterior
  no siga viendo la franja.

### feat(ui): los iconos de redes también en el sidebar, bajo «Contacto»

Segunda ubicación de los mismos seis enlaces, al final de la navegación lateral. Para no
duplicar los `path` —ni arriesgar que las dos copias se desincronicen— los SVG pasan a un
**sprite `<symbol>`** declarado una sola vez tras el enlace de salto, y ambos sitios lo
referencian con `<use href="#i-…">`.

- `.social-icons--side`: rejilla de **3 columnas × 2 filas**. En una sola fila los 6 iconos
  pedirían 314px y el interior del sidebar mide 271px, así que el sexto caía solo a una segunda
  línea. Se conserva el objetivo táctil de 44×44px.
- Lista sin `<nav aria-label>`: un segundo landmark con el mismo nombre que el del footer sería
  ambiguo al navegar por landmarks. Cada enlace ya lleva su `aria-label`.
- Ocupan el hueco vacío que quedaba entre «Contacto» y el panel de Vista.

### feat(ui): footer con las redes como iconos, tras `#contacto`

Las redes estaban repartidas en **dos filas de enlaces de texto**: una en el hero
(GitHub/GitLab/LinkedIn/YouTube) y otra dentro de `#contacto` bajo el rótulo «También»
(YouTube/X/TikTok/GitLab), esta última con `data-min-level="1"`, así que un reclutador —la vista
por defecto— nunca la veía. Se unifican en un `<footer>` al cierre de la página.

- Seis iconos: GitHub, GitLab, LinkedIn, YouTube, X y TikTok. Visibles en las **4 vistas**.
- **SVG en línea**, no una librería de iconos: la CSP (`img-src`/`default-src 'self'`) no admite
  hosts externos. `fill: currentColor` los hace seguir el tema claro/oscuro sin duplicar reglas.
- Cada enlace con `target="_blank"` **y `rel="noopener noreferrer"`** — abre en pestaña nueva sin
  ceder el `window.opener` de la pestaña actual.
- Objetivo táctil de 44×44px; los 6 caben en una fila a 375px sin desbordar.
- `<nav aria-label="Redes sociales">` envolviendo la lista: `aria-label` sobre un `<ul>` pelado
  es un uso inválido que `html-validate` rechaza (`aria-label-misuse`).
- El `©` se traslada del final de la tarjeta de contacto al footer, conservando sus 6 idiomas y
  el `id="year"` único.

Efecto colateral medible: el aviso de `validate.js` sobre enlaces externos sin `rel="noopener"`
baja de **110 a 102** — los 8 enlaces de texto retirados usaban solo `rel="noreferrer"`.

### feat(ui): foto de perfil en la cabecera del sidebar

Sustituye el monograma provisional «VA» por la foto real, en el mismo círculo con doble anillo
de acento. La original (`IMG-20240206-WA0033.jpg`, 864×1152, 91 KB) no sirve tal cual para un
avatar: es 3:4 y en un círculo de 104px se recortaría por el centro del torso.

- Derivada `assets/icons/avatar-vladimir.jpg` — recorte cuadrado 610×610 centrado en el rostro,
  reescalado a 320×320 (3× el tamaño de pantalla, nítido en pantallas retina) y comprimido a
  **17 KB, un 81% menos** que el original.
- La original pasa a `assets/backups/2026-08-14/` — `scripts/sync-web.ps1:21` excluye `backups`,
  así que deja de viajar dentro del APK y solo queda como fuente para regenerar el recorte.
- `alt=""` deliberado: el nombre va como texto dentro del mismo enlace y un alt descriptivo lo
  duplicaría al lector de pantalla.
- `service-worker.js`: avatar añadido al `APP_SHELL` y caché a `v10-shell-sidebar`, para que el
  nuevo shell y la foto no queden servidos desde la caché anterior.

### fix(csp): el widget de repos se renderizaba sin estilo — la CSP bloqueaba sus `style=`

`app.js` construía tres fragmentos de HTML con atributos `style=` inline. La CSP del propio
sitio (`index.html:24`) declara `style-src 'self' https://fonts.googleapis.com` **sin**
`'unsafe-inline'`, así que el navegador bloqueaba cada uno y emitía un error de consola por
elemento — decenas por carga, con `#recentRepos` mostrando sus badges sin el tamaño previsto.

La causa de fondo: **`.pill.mini` nunca tuvo regla en `styles.css`**. La clase estaba en el
markup desde el principio, pero su tamaño compacto vivía solo en el `style=` bloqueado; sin él
los badges heredaban el `.pill` completo (12px / 8-10px de padding).

- `.pill.mini` → `font-size: .65rem; padding: .1rem .35rem; vertical-align: middle`.
  Selector compuesto a propósito: `index.html:304` usa un `.mini` suelto que no debe cambiar.
- `.chips--stats` → `margin: 10px 0 .75rem`. Conserva el `margin-top: 10px` que venía de
  `.chips`, ya que el inline solo fijaba `margin-bottom`.
- `app.js:251,343,354` pierden los `style=`. **No se tocó la CSP.**

Verificado en pestaña limpia con el widget cargado en vivo desde GitHub: 12 badges renderizados
a 27×20px, fila de estadísticas con sus 4 pills, **0 elementos con `[style]`** en el documento
y **0 errores de consola**. Los dos hashes que la CSP reportaba
(`81qkNU…`, `IdMo/tO…`) corresponden exactamente a las dos cadenas eliminadas.

[BACKUP] `assets/backups/2026-08-14/app.js_v1` — corrección CSP
[BACKUP] `assets/backups/2026-08-14/styles.css_v2` — corrección CSP

### feat(ui): shell de dos columnas — sidebar fijo + contenido centrado

Reorganización de la distribución de la página tomando como referencia el reparto de
`charlyautomatiza.tech`. Cambia **dónde vive cada cosa**, no la identidad visual: se conservan
la paleta (`--accent: #70a5ff`), el toggle claro/oscuro y la tipografía del sistema.

**Antes:** topbar horizontal sticky sobre una sola columna. El nav, las 4 vistas y los ajustes
competían por el ancho de la barra; en 820px se apilaban en tres filas que comían ~190px de
alto útil antes del primer contenido.

**Ahora:** rejilla `304px | 1fr` — el mismo reparto que la referencia.

- **Sidebar** (`19rem`, `position: sticky`, `100dvh`): avatar monograma con doble anillo de
  acento, nombre y rol, navegación **vertical** (sin wrap), y al pie el panel de Vista con los
  4 chips en 2×2 más idioma y tema. En <1024px pasa a **drawer off-canvas** con velo, bloqueo
  de scroll, cierre por velo/Escape/click en enlace, y botón flotante ☰.
- **Hero como tarjeta** (borde, radio 26px, degradado 135°): titular solo en la columna
  izquierda y todo el apoyo —lead, flujo IA, contexto, pills, CTAs, redes— en la derecha.
  Proporción resultante 248/390px, prácticamente la de la referencia (233/374).
- **Tarjetas de perfil** pasan de columna estrecha lateral a **fila** bajo el titular
  (`auto-fit, minmax(300px, 1fr)`), separada por regla.

`index.html`, `styles.css` (+333 líneas, bloque nuevo al final) y `app.js` (`initMenu`).
Sin tocar el sistema de 6 idiomas ni la lógica de vistas: ambos siguen resolviéndose sobre
`document`, y el nav pasa de 3→8→6→3 enlaces visibles al alternar Reclutador/Profundo/Freelance.

Verificado a 1280×800 y 375×812: **0 desbordes** en las 14 secciones de la vista Profundo,
sin scroll horizontal. `node scripts/validate.js` → 55 OK / 0 errores; `html-validate` → exit 0.

[BACKUP] `assets/backups/2026-08-14/index.html_v1` — rediseño de distribución
[BACKUP] `assets/backups/2026-08-14/styles.css_v1` — rediseño de distribución

## 2026-08-13 — Móvil y agente

### fix(mobile): el APK empaquetaba la carta de recomendación firmada

Al validar la migración a pnpm compilando el APK de verdad, el artefacto salió correcto pero
con contenido que no debía viajar. `sync-web.ps1` copiaba `assets/` entero a `apps/mobile/www`:

- **`por_solicitud/carta-recomendacion-original.pdf`** — la carta **firmada**, que se entrega a
  petición y que `index.html` no enlaza. Iba dentro del APK, extraíble descomprimiéndolo.
- **`no_aplica/`** — 11 archivos (1,3 MB) de versiones descartadas que `CLAUDE.md` prohíbe publicar.
- **`backups/`** — 2,97 MB de PDFs históricos ya superados, el 41% del APK.

Ninguna de las tres está referenciada en `index.html`. El script ahora copia `assets/`
excluyéndolas. APK: **7,24 → 4,05 MB (−44%)**, con los 30 PDFs públicos intactos.

### chore(mobile): migración a pnpm verificada de extremo a extremo

`mobile-android-build.ps1` completo sobre el SDK real: `pnpm install` → `pnpm exec cap sync
android` → Gradle → **BUILD SUCCESSFUL**, APK firmado de debug.

Comprobado **dentro** del binario, no solo en el log: 43 archivos en `assets/public`, los 30
PDFs, `index.html` de 309 KB con los 5 grupos y las 43 cards, más `app.js`, `styles.css`,
`manifest.webmanifest` y `service-worker.js`. Un build en verde no prueba un artefacto correcto.

### feat(agents): agente `portfolio-sync`

Agente de IA que ejecuta el flujo del skill `sync-portfolio`, instalado en el proyecto
(`.claude/agents/`) y en el ámbito global (`~/.claude/agents/`). Incorpora la guardia de
confirmación, la auditoría profunda previa, el uso obligatorio de `pnpm`, y las verificaciones
que hoy costó descubrir: medir el **ancho** de las cards y no solo la altura, buscar tuplas en
crudo y variation selectors en el texto extraído de los PDFs, y comparar la longitud de las
listas entre los 6 idiomas. Incluye la tabla de clases de bug conocidas del inyector.

## 2026-08-13 — UI

### feat(ui): #proyectos agrupado y plegable — la sección pesaba el 35% de la página

`#proyectos` había crecido por sincronizaciones a **35 cards de igual peso** en una rejilla plana:
4.789 px, más que todo el modo Reclutador completo. El sync solo sabe añadir, nunca jerarquizar.

- **5 grupos** con la misma taxonomía del README del perfil: Productos con distribución real ·
  Laboratorios de ingeniería · IA aplicada · Currículos técnicos · Ciencia y educación.
  Encabezado y contador por grupo, en los 6 idiomas.
- **Se muestran 4 cards por grupo** y el resto se despliega con «Ver los otros N». El contador
  se calcula sobre las cards **visibles en la vista activa**: al pasar a Profundo incluye las de
  nivel 2. Un grupo que cabe entero no muestra botón.
- El plegado usa `data-collapsed`, **no** `data-hidden`: `setView()` reescribe `data-hidden` en
  todo `[data-min-level]` en cada cambio de vista y se pisarían mutuamente.
- Dentro de cada grupo, las cards **sin** `data-min-level` van primero, así las que se ven en
  todas las vistas nunca quedan plegadas.
- La card confidencial (sin repo) queda destacada fuera de los grupos.

Resultado: `#proyectos` **4.789 → 2.633 px (−45%)**; la página en vista Normal pasa de
**18,9 → 15,8 pantallas** y en Profundo de 25,9 → 22,5. La vista Reclutador no cambia (6,5).

### feat(ui): descripciones recortadas a 2 líneas, sin perder texto

Se recorta con `line-clamp` por CSS y la card se expande al pulsar la descripción, en vez de
partir el texto en «resumen + resto» dentro del HTML. **El texto completo permanece en el DOM**
(65.895 caracteres): partirlo habría sacado la mitad de cada descripción del alcance de los
crawlers, de `llm.txt` y del posicionamiento, que es justo lo que este sitio cuida. Solo se
vuelve pulsable la descripción que de verdad está recortada, y eso se re-evalúa al desplegar un
grupo o cambiar de vista, porque una card plegada mide 0.

### fix(sync): las cards nuevas ahora entran en su grupo

Con la nueva estructura, el anclaje anterior habría metido toda card nueva en el último grupo
(«Ciencia y educación»). Añadido `REPO_GROUPS` con los 34 repos y `repo_group()` con heurística
para los futuros —marcada como `[heurística: revisar]` en el log—, y `_insert_card_in_grid()`
acepta el grupo destino.

### fix(ui): los grupos quedaban dentro de la rejilla de 2 columnas

Regresión introducida por el cambio anterior y visible en producción: los 5 `.project-group`
se insertaron **dentro** del `<div class="grid">` de 2 columnas que ya envolvía las cards.
Cada grupo pasó a ocupar una celda de 533 px —se colocaban de dos en dos, `productos` al lado
de la card destacada— y la rejilla anidada de cada grupo partía las cards a **259 px**.

- El contenedor exterior de `#proyectos` pasa de `.grid` a `.project-groups` (bloque), así los
  grupos se apilan a ancho completo y la rejilla interna de cada uno vuelve a dar 2 × 533 px.
- La card destacada (confidencial) se envuelve en su propia `.grid` para conservar su ancho.

Verificado: cards a **533 px**, idénticas a las de `#demos`, que no se tocó; 0 elementos
desbordados en las 4 vistas; 35 cards intactas; 6 idiomas OK.
`#proyectos` **4.789 → 3.037 px (−37%)** y la vista Normal 18,9 → 16,4 pantallas (viewport
1280×720, el mismo del diagnóstico inicial).

### fix(ui): scroll horizontal en móvil por la barra de vistas

Defecto **preexistente**, no introducido aquí (el CSS de `.views` es idéntico al de `4ded0a9`):
con `flex-shrink: 0`, la barra medía 420 px dentro de un padre de 335 px, desbordaba ~22 px y
ponía scroll horizontal en **toda** la página a 375 px de ancho. Se le permite encoger y
envolver en el breakpoint de 820 px. Verificado: 0 elementos desbordados en móvil.

### chore(pwa): `CACHE_NAME` v7 → v8 → v9

Sin bumpear el nombre de caché, el service worker seguiría sirviendo el `styles.css` y el
`app.js` viejos a quien ya tuviera el sitio instalado.

## 2026-08-13

### sync-portfolio (automático — 2026-08-13)

- `api/v1/`: generated_at → 2026-08-13
- Repos nuevos integrados: computational-mathematics-program, modern-business-creation-program, executive-leadership-founder-program, finance-and-banking-evolution-program, blockchain-learning-path, universal-code-scanner, sandbox-labs, artificial-intelligence-evolution-program, rootcause-web-inspector, violin-adventure, multi-cloud-engineering-program, neural-network-training-labs, polyglot-programming-labs
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 30 PDFs regenerados (5 tipos × 6 idiomas)
- Backup en `assets/backups/2026-08-13/`

### fix(sync): 3 bugs de causa raíz en sync-portfolio.py

El apply automático dejó datos incorrectos. Se corrigió el sincronizador, no solo su salida:

- **Cuadros negros ■ (recurrencia del 2026-07-17)**: `strip_emojis()` no cubría los variation
  selectors. Al quitar el emoji dejaba U+FE0F huérfano y reportlab lo pintaba como ■. En julio
  se limpiaron los scripts generados pero no la función; por eso volvió. Ahora `_EMOJI_RE`
  incluye `FE00–FE0F`, ZWJ (`200D`), keycap (`20E3`) y `2B00–2BFF`, y colapsa espacios dobles.
- **Colisión de claves de URL**: `repo_key()` usaba la primera palabra del repo, así
  `rootcause-web-inspector` → `rootcause`, clave ya ocupada por `rootcause-windows-inspector`.
  El guard de "clave existente" saltaba la inserción y la entrada **heredaba la URL de otro repo**.
  Ahora extiende la clave (`rootcause_web`, `modern_business`) cuando hay colisión.
- **Cards fuera del grid**: `CARD_ANCHOR` apuntaba al `<p>` de la nota IA, que vive _después_
  del `</div>` del grid. Las 13 cards nuevas quedaban como hermanas del grid y se renderizaban
  a ancho completo. Nuevo `_insert_card_in_grid()` ancla en el `</div>` de cierre del grid.
- **Dedupe por subcadena** en `projects_ats`: `if key in segment` hacía match de `multi` dentro
  de `multijugador`, saltando Multi-Cloud en casi todos los idiomas. Ahora compara la tupla exacta.

### fix(data): correcciones manuales tras el apply

- **Enlaces reapuntados** (4): Rootcause Mobile Inspector, Rootcause Web Inspector, Modern
  Business Creation y Modern Cybersecurity apuntaban al repo equivocado en los CV ATS.
- **Entradas faltantes** (8): 3 en `projects_ats` ES y 5 en `projects_rec` EN/PT.
  Cobertura final: 13/13 repos nuevos en el CV reclutador de los 6 idiomas.
- **Cards nuevas traducidas** a EN/PT/IT/FR/ZH (13 cards × 5 idiomas); el apply las dejaba en español.
- **Datos desactualizados** (4 cards × 6 idiomas): Modern Gamedev 45 clases/~292/18 partes →
  **352 clases en 22 partes** y 6 → **10 labs Godot**; Problem Driven 5 stacks/60 casos →
  **7 stacks/84 casos** (+Go, +Rust); Claude Skills Toolkit 10 → **14 skills**;
  RootCause Mobile APK v0.2.1 → **v0.8.0** (+stalkerware, evidencia PDF 5 idiomas, sin permiso INTERNET).
- **`projects.json`**: `python-data-science-program` v3.8.0 → **v3.11.0** (release real).
- **Fechas**: `buildDate` → 2026-08-13 y tag del hero → Ago/Aug/Ago/Ago/Août/2026年8月.
- **No degradados** por verificación contra releases reales: `unikernel-labs` sigue en **v2.0.0**
  (la descripción corta de GitHub dice "v1", está stale upstream) y `social-bot-scheduler` en
  **v4.9.1** (el detector leyó un v4.3.0 del texto del dashboard — falso positivo).
- 30 PDFs regenerados de nuevo tras las correcciones: 0 caracteres problemáticos,
  CV reclutador multipágina intacto (6–7 págs).

### fix(cv): los CV reclutador EN/IT/FR/ZH imprimían tuplas de Python en crudo

Defecto **preexistente** (ya venía publicado con 7–11 tuplas por idioma; el sync de hoy lo
amplificó a 36–44). Causa raíz: `_inject_per_language` guardaba los offsets de los bloques de
idioma UNA vez y los reasignaba dentro del bucle —lo cual no afecta a la iteración en curso—,
así que tras la primera inserción todos los offsets restantes quedaban corridos y las entradas
caían en la lista equivocada:

- 101 tuplas de `projects_ats` habían caído dentro de `projects_rec` → el CV reclutador
  imprimía `('Problem Driven Systems Lab — …', 'problem')` como texto.
- 130 entradas de repo habían caído dentro de `vp` del portafolio → los 5 portafolios no-ES
  listaban los repos bajo **"Propuesta de Valor"** en vez de "Proyectos".
- 118 entradas de proyecto habían caído dentro de `ats_experience` y `experience` → los CV ATS
  listaban proyectos dentro de la **experiencia laboral**.

Corregido el inyector (una sola función `_inject_per_language` que recalcula offsets en cada
iteración, usada por los 4 puntos de inserción) y reparados los datos ya inyectados.
Verificación sobre los 30 PDFs: **0 tuplas en crudo** (antes 101).

### feat(cv): ATS y CV reclutador normalizados en los 6 idiomas

Los documentos tenían contenidos dispares por idioma: ATS es=31 · en=17 · pt=11 · it/fr/zh=9.

- **ATS**: conjunto canónico de **35 proyectos idéntico en los 6 idiomas**, sin duplicados
  (EN traía `rootcause` ×3 y `automa` ×2). Puntuación respetada por idioma (dos puntos simple, con espacio fino en FR y de ancho completo en ZH).
- **CV reclutador**: 34 entradas en los 6 idiomas.
- **Experiencia**: 5 viñetas reales en los 6 idiomas (antes hasta 31 por contaminación).
- Las 9 entradas curadas y traducidas a mano se conservaron intactas.
- Drift en las curadas alineado: AWS 15 → **16 casos A–P** (EN/IT/FR/ZH), Social Bot ZH
  9 → **18+ motores DB**, LangGraph FR/ZH del texto viejo a **25/25 backends v4.15**.
- Páginas ya consistentes entre idiomas: reclutador 6–7 · ATS 3–4 · portafolio 4–5.

### fix(data): descripciones de PDFs alineadas con la web

El inyector solo añade repos nuevos, nunca actualiza los existentes; por eso los PDFs seguían
diciendo _"Modern Gamedev — 45 clases de ~292"_ con la web ya en 352. Refrescados desde GitHub:
Modern Gamedev, Problem Driven, Claude Skills Toolkit, RootCause Mobile y Python Data Science.
**No** se refrescaron `automa-pc` ni `rootcause-windows-inspector`: su descripción corta de
GitHub es más pobre que la etiqueta curada a mano el 2026-07-17.

### fix(sync): el detector de version drift leía la versión equivocada

`detect_version_drift` tomaba cualquier `vX.Y.Z` del cuerpo del README. En
`social-bot-scheduler` leía el `v4.3.0` del texto del Master Dashboard e ignoraba el badge
`version-4.9.1` (sin prefijo `v`). Ahora usa el **tag del último release** como fuente primaria
y el README como fallback, ampliado a los badges shields.io.

### chore(mobile): apps/mobile de npm a pnpm, verificado

`apps/mobile` ya declaraba `packageManager: pnpm@11.0.0` y tenía `pnpm-lock.yaml`, pero
`mobile-android-build.ps1` y `mobile-android.ps1` seguían llamando `npm.cmd install`.
Migrados a `corepack pnpm install` / `pnpm exec cap`. `-ForceNpmInstall` → `-ForceInstall`
con alias retrocompatible.

Requirió `apps/mobile/pnpm-workspace.yaml` con `nodeLinker: hoisted`: con el linker aislado por
defecto, `cap sync android` escribía en `capacitor.settings.gradle` una ruta
`node_modules/.pnpm/@capacitor+android@6.2.1_.../` que embebe la versión exacta y se rompe en
cada bump. En pnpm ≥ 10 ese ajuste va en `pnpm-workspace.yaml`, **no** en `.npmrc`.
Verificado: `pnpm install` + `cap sync android` OK y la ruta Gradle vuelve a
`../node_modules/@capacitor/android/capacitor`, idéntica a la versionada. El build Gradle del
APK no se ejecutó (requiere Android SDK).

### docs(profile): README del perfil GitHub actualizado

El commit del sync (`2827ec5`) resultó **vacío** —0 adiciones— pese a reportar éxito, así que
el README seguía en su estado del 2026-08-05. Pasada completa preservando el esquema visual
(tablas, mermaid y el bloque `<!-- STATS -->` que mantiene su propio workflow):

- **+5 repos**: Matemática computacional (360), Finanzas y Banca (356), Creación de empresas
  (336), Liderazgo ejecutivo (288) y Sandbox Labs (36 casos).
- **Cifras contadas**, no declaradas, con el mismo método del workflow (`classes/<parte>/NNN-`):
  GameDev 292 → **352** y 6 → **10 labs Godot**; total 1.508 → **1.928 clases en 7 programas**.
- Blockchain 19 → **28 módulos** (70 prácticas · 186 pruebas); Multi-Cloud manual 1.537 →
  **1.220 páginas**; landings 18 → **24** (verificadas vía API); RootCause Mobile **v0.8.0**.
- La prosa dejó de duplicar a mano el total que ya mantiene el workflow.

### chore(tooling): npm → pnpm en la documentación

`package.json` ya declaraba `packageManager: pnpm@11.0.0`, pero los skills y `CLAUDE.md` seguían
instruyendo `npm test` / `npm run lint:md`. Actualizados `sync-portfolio`, `build-deploy-zip`,
`portfolio-release-guard` y `CLAUDE.md`. **Pendiente**: `scripts/mobile-android-build.ps1` y
`scripts/mobile-android.ps1` aún invocan `npm.cmd install`; no se tocaron porque cambiar el
gestor en un proyecto Capacitor exige lockfile propio y validación de un build Android real.

## 2026-07-17

### fix(pdf): CV reclutador/ATS crece a multipágina + limpieza de emojis

Corrección de la regeneración rota del sync (el CV desbordaba a la sidebar y mostraba cuadros negros):

- **Layout multipágina** (`generate-unified-cv.py`): el template `recruiter` ahora llena la sidebar primero y su columna principal desborda a una **página de continuación a ancho completo** (`recruiter_cont`, mismo header navy, sin sidebar) en vez de derramarse sobre CONTACTO/SKILLS. El CV crece a 2 páginas de reclutador cuando el contenido lo requiere.
- **Cuadros negros ■ eliminados**: el `strip_emojis` del sync dejaba el "variation selector" U+FE0F huérfano (🎮🛡️🕹️ → ■). Limpiados FE0E/FE0F/ZWJ + rangos de emoji en `generate-all-languages.py` y `generate-portfolio.py`.
- **Contenido del CV actualizado** (6 idiomas): RootCause v0.11.0 → **v0.19.0**, Automa v0.2.0 → **v0.3.0** (27 flows · 150 tests), AWS 15 → **16 casos A–P**, Social Bot 9 → **18+ motores DB**, LangGraph "25 demos" → **25/25 backends v4.15**.
- 18 PDFs regenerados (12 CVs + 6 portafolio), verificados: 0 cuadros negros, layout correcto.

### sync-portfolio (auditoría profunda + curaduría manual)

Sincronización completa tras ~1 mes de congelamiento (último push del sitio: 2026-06-20). Se auditaron 22 repos públicos vía READMEs reales; 7 repos nuevos y drift de versiones en 6 repos existentes.

- **`api/v1/`**: `generated_at` → 2026-07-17 en los 6 JSONs.
- **Repos nuevos integrados** (JSON + scripts PDF + cards HTML × 6 idiomas): rootcause-mobile-inspector, modern-gamedev-program, modern-cybersecurity-program, machine-operator-program, rhino-suite, human-genome-labs, wsl-labs.
- **Version drift corregido** en `projects.json` y cards HTML:
  - automa-pc v0.2.1 → **v0.3.0** (20 → 27 flows; 115 → 150 tests; familia de vigilancia web con evidencia SHA-256).
  - unikernel-labs v1 → **v2.0.0** ("Docker Desktop para unikernels"; API local endurecida).
  - social-bot-scheduler v4.3.1 → **v4.9.1** (19 casos operativos · 18+ motores de BD · auditoría Docker end-to-end).
  - rootcause-windows-inspector v0.11.0 → **v0.19.0** (reposicionado como software forense de ciberseguridad; tabs Red/Autostart; distribución Scoop/Winget/Chocolatey).
  - langgraph-realworld → **v4.15.0** (25/25 backends, hardening adversarial).
  - claude-skills-toolkit: 7 → **10 skills** (v0.2.0).
- **Cloud/AWS**: 15 casos (14 completados) → **16 casos A–P, todos completados** (Caso P Strands Agents desplegado en AWS); backlog solo Fases 2–3 del Caso M. Alineado con el monorepo GitLab.
- **RootCause**: regla histórica "permanentemente oculto" derogada (público desde 2026-06-20). Retirado de `HIDDEN_REPOS` en `sync-portfolio.py` y de `EXCLUDED` en `rank-repos.py`; SKILL.md actualizado.
- **`rootcause-landing`**: repo eliminado de GitHub (404). Retirada la referencia `landing_repo` de `projects.json`.
- **Fechas** en index.html: `buildDate` → 2026-07-17; hero tag → "Nuevo · Jul 2026" (6 idiomas).
- **[BACKUP]** `assets/backups/2026-07-17/` — 30 PDFs respaldados antes de regenerar.
- **PDFs**: 30 regenerados (12 CVs + 6 portafolio + 6 logros + 6 cartas) sin emojis/puntos negros.
- Nuevo script `scripts/generate-cv-capacitaciones.py` (CV instructor/relator → `assets/no_aplica/`).

## 2026-06-20 (VII) — APK v2.3.0 generado y publicado · referencias actualizadas

### Build APK

- **Script**: `scripts/mobile-android-build.ps1` (skill `portfolio-mobile-direct-build`).
- **Stack**: Capacitor 6 + Android Gradle Plugin 8 + Java 19.
- **Pasos**: sync web → `apps/mobile/www` · `cap sync` · `gradlew assembleDebug`.
- **Resultado**: `app-debug.apk` · **6.6 MB** · BUILD SUCCESSFUL en 56s.
- **SHA-256**: `eabf4095a54d345ae79c9ecc96007cbb076604234be108d9fd369cbc60057c9f`.

### Release publicado

- Tag: **`v2.3.0`** — [GitHub release](https://github.com/vladimiracunadev-create/vladimiracunadev-create.github.io/releases/tag/v2.3.0).
- Asset: `portfolio-app-v2.3.0-debug.apk` (upload vía `gh release create`).
- URL `…/releases/latest/download/portfolio-app-v2.3.0-debug.apk` → HEAD 200.

### Hitos incluidos en el bundle (desde v2.2.0)

Vista Freelance · default Reclutador con `VIEW_SCHEMA` migration · sección `#productos` (8 cards) · card RootCause en `#productos` + `#proyectos` · botones Release/Commits en todos los cards · SW v7 con `cache: 'no-cache'` · reorganización 5/4/4 secciones · 18 PDFs regenerados con bullets RootCause + Automa en 6 idiomas.

### `index.html`

- `#descargas` "Otras Versiones" / Android (APK): `portfolio-app-v2.2.0-debug.apk` → `portfolio-app-v2.3.0-debug.apk`.

### `api/v1/projects.json`

- Sin cambio — el portfolio app no se lista como producto (decisión 2026-06-19 VI: el sitio mismo no se incluye en su propia vitrina de productos para evitar recursividad).

---

## 2026-06-20 (V) — Nueva vista "Freelance" (curaduría para clientes que evalúan contratación por proyecto)

Las 3 vistas existentes (Reclutador / Normal / Profundo) son **jerárquicas** (cada una incluye la anterior). Se agrega una **4ª vista paralela** específica para el pitch freelance: muestra lo que un cliente potencial necesita para decidir si contratar trabajo por proyecto, oculta lo que pertenece más al pitch de empleo corporativo o a la narrativa interna.

### Botón nuevo · "Freelance" (6 idiomas)

- ES/EN/PT/IT/FR: `Freelance` · ZH: `自由职业` (matches el nav existente `#modalidades`).
- Tooltip: _"Vista curada para clientes que evalúan contratación por proyecto"_.

### Curaduría

**Visible en Freelance** (lo relevante para un cliente):

- Hero · `#resultados` · `#productos` · `#demos` · `#experiencia` · `#servicios` · `#modalidades` · `#descargas` · `#contacto`.

**Oculto en Freelance** (no aporta al pitch de contratación por proyecto):

- `#evolucion` — pilares técnicos genéricos.
- `#proyectos` — duplica `#productos` (productos = proof of execution, repos = catálogo técnico).
- `#roles` — alcance corporativo (junior/senior/staff…).
- `#flujo-ia` — narrativa meta de flujo IA.
- `#referencias` — cartas corporativas (ya cubierto por carta de recomendación en `#descargas`).

### Implementación

- **Atributo `data-freelance-hide="true"`** agregado a las 5 secciones a ocultar + 2 entradas de nav (`#proyectos`, `#roles`).
- **`app.js`** — `setView()` extendido: cuando `view === "freelance"` ignora la jerarquía de niveles (muestra todo lo de `data-min-level`) y luego oculta los marcados con `data-freelance-hide`. Cuando se vuelve a un nivel jerárquico, limpia el flag freelance-only.
- La vista persiste en `localStorage.portfolio_view` igual que las otras.

### Por qué "Freelance" como nombre

- Es el término universal y bilingüe (ES/EN).
- Coincide con el label del nav `#modalidades` que ya dice "Freelance" en todos los idiomas.
- Otras alternativas consideradas y descartadas: "Cliente" (ambiguo), "Independiente" (largo + no se usa fuera de español), "Contratar" (acción, no perfil).

---

## 2026-06-20 (IV) — Re-balance Normal vs Profundo (identidades claras por nivel)

Tras la primera reorganización (III), la asimetría seguía siendo grande: Normal con 6 secciones, Profundo con apenas 2. Se mueven `#servicios` y `#modalidades` de nivel 1 → 2 para que cada nivel tenga una identidad clara.

### Identidades por nivel

| Nivel | Identidad | Secciones añadidas |
|---|---|---|
| **0 · Reclutador** | "¿Puedo confiar y qué descargar?" | resultados · productos · experiencia · descargas · contacto |
| **1 · Normal** | "Exploración técnica" | + evolucion · proyectos · demos · roles |
| **2 · Profundo** | "Engagement: comercial + colaboración + meta" | + servicios · modalidades · flujo-ia · referencias |

Distribución final balanceada: **5 / 4 / 4**.

### Cambios

- `#servicios`: nivel 1 → 2 (oferta comercial; el visitante normal explora trabajo, el profundo evalúa contratar).
- `#modalidades`: nivel 1 → 2 (formatos de colaboración con sliders — detalle deep).
- Nav entries actualizadas: `#servicios` y `#modalidades` reciben `data-min-level="2"`.

---

## 2026-06-20 (III) — Reorganización de niveles (reducir sobrecarga visual sin perder funcionalidad)

Aprovechando el sistema de 3 vistas que ya existía (Reclutador / Normal / Profundo), se redistribuyen las secciones para que el reclutador en nivel 0 vea solo lo esencial. Sin tocar contenido, sin perder funcionalidad — todo sigue accesible escalando de vista.

### Reorganización por nivel

| Sección | Antes | Ahora |
|---|---|---|
| `#resultados` | nivel 0 | nivel 0 (sin cambio) |
| `#productos` | nivel 0 | nivel 0 (sin cambio — vitrina principal) |
| `#experiencia` | nivel 0 | nivel 0 (sin cambio) |
| `#descargas` | nivel 0 | nivel 0 (sin cambio — CVs y cartas) |
| `#contacto` | nivel 0 | nivel 0 (sin cambio) |
| `#evolucion` | nivel 1 | nivel 1 (sin cambio) |
| `#proyectos` | nivel 0 | **nivel 1** ← evita duplicación con #productos |
| `#demos` | nivel 0 | **nivel 1** |
| `#roles` | nivel 0 | **nivel 1** |
| `#servicios` | nivel 0 | **nivel 1** |
| `#modalidades` | nivel 0 | **nivel 1** |
| `#flujo-ia` | nivel 1 | **nivel 2** ← narrativa meta, recruiter no la necesita |
| `#referencias` | nivel 0 | **nivel 2** ← ya cubierto por carta de recomendación en #descargas |

**Resultado:** nivel 0 (Reclutador) baja de 11 secciones visibles a **5 esenciales**: hero + resultados + productos + experiencia + descargas + contacto.

### Cambios complementarios

- **Nav principal**: links a #proyectos, #demos, #roles, #servicios, #modalidades reciben `data-min-level="1"` → desaparecen del nav en vista Reclutador (no quedan links muertos).
- **Hero CTAs**: el botón "Ver proyectos" cambia a "Ver productos" (apunta a `#productos` que sí está en nivel 0). El "Ver proyectos" original baja a `data-min-level="1"`. En 6 idiomas.
- **Ninguna sección eliminada**: todas siguen presentes y funcionales al escalar la vista.

---

## 2026-06-20 (II) — Cierre integral del ciclo RootCause

Tras pasar a público `rootcause-windows-inspector`, se sincroniza el resto del ecosistema (CLAUDE.md, #proyectos, README, llm.txt, PDFs) + auditoría completa de enlaces.

### CLAUDE.md — regla 9 derogada

Antes: _"RootCause es permanentemente oculto — no mencionarlo en ningún output público"_.
Ahora: _"RootCause es **público desde 2026-06-20**: el repo `rootcause-windows-inspector` pasó de privado a público y el producto está en el portafolio (sección #productos, card propio en #proyectos, mención en README/llm.txt/PDFs). Regla histórica derogada por autorización explícita del usuario en la sesión 2026-06-19/20."_

### `index.html` — sección `#proyectos`

- Nuevo card RootCause (8º card) en 6 idiomas, después de Python Data Science Program.
- Tags: Forensics · Rust, chips: Rust edition 2024 / Windows 10/11 / ETW · WPR / 5 ediciones / 11 releases.
- Botones: GitHub (repo principal) + Release v0.11.0 + Landing.

### `README.md` pilar 9 (nuevo)

Pilar dedicado: _"Producto comercial Windows: RootCause Windows Inspector v0.11.0 — diagnóstico forense escrito en Rust (edition 2024) con 5 ediciones publicadas, ETW · WPR, SHA256SUMS por release, 11+ releases tagueadas."_

### `llm.txt`

- About párrafo: añadido _"Windows forensic diagnostics product (RootCause Windows Inspector v0.11.0 in Rust edition 2024, 5 editions: GUI Setup.exe / Portable .zip / CLI single-binary rootcause.exe / PowerShell .psm1 / VS Code .vsix)"_.
- Technology Stack: añadida línea _"Rust forensics (RootCause Windows Inspector): ETW + WPR, 5 editions per release, SHA256SUMS"_.

### PDFs — 18 regenerados con backup

- `[BACKUP] assets/backups/2026-06-20/*.pdf` — 30 PDFs previos.
- `scripts/generate-all-languages.py`: bullet RootCause agregado en `projects` y `projects_ats` + entrada `"rootcause"` en `PROJECTS_URLS`.
- `scripts/generate-portfolio.py`: bullet RootCause agregado en los 6 bloques de idioma (separadores `:`, `:` con espacio inicial, y `：`).
- Regeneración: 12 CVs (cv-reclutador × 6 + cv-ats × 6) + 6 portafolios. Carta de recomendación y declaración de logros sin cambio (no enumeran proyectos).

### Auditoría integral de enlaces

Extracción y verificación HEAD de los 58 URLs `github.com`/`gitlab.com` en `index.html`:

- **57/58 → 200 OK**.
- **1 → 404 detectado y corregido**: `…/releases/latest/download/app-debug.apk` (nombre del asset cambió en v2.2.0). Reemplazado por `portfolio-app-v2.2.0-debug.apk` en la sección `#descargas` (botón Android · APK de "Otras versiones"). Verificado 200 OK.
- **58/58 → 200 OK final**.

---

## 2026-06-20 — rootcause-windows-inspector pasó a público · card RootCause reajustado

El usuario migró `rootcause-windows-inspector` de **privado → público** (push 2026-06-20). Esto cambia la arquitectura del card:

### Cambios en el ecosistema RootCause

- **`rootcause-windows-inspector`** ahora es público — es el repo principal del producto (Rust edition 2024), con 11+ releases (v0.5.0 → v0.11.0).
- **`rootcause-landing/` Pages → 404**: la landing del repo separado fue deshabilitada. La landing real ahora vive en `/rootcause-windows-inspector/` (200 OK).
- Releases del rootcause-landing → 404 (movidas/desactivadas; la fuente única son ahora las releases del repo principal).

### Card RootCause en `#productos` (rehecho)

- **Landing**: `https://vladimiracunadev-create.github.io/rootcause-windows-inspector/` (antes: rootcause-landing — broken).
- **GitHub**: `vladimiracunadev-create/rootcause-windows-inspector` (antes: rootcause-landing).
- **Descargas directas** (todas desde el repo principal, `/releases/latest/download/`):
  - `RootCause-Setup.exe` (GUI installer)
  - `RootCause-Portable.zip` (GUI portable)
  - `rootcause.exe` (CLI single-binary — **nuevo**, aparece en v0.11.0)
  - `RootCause-VSCode-Extension.vsix`
- **Botón "Todas las ediciones"** → `/releases/latest` (incluye CLI-Portable.zip y .psm1).
- **`editions_count: 4 → 5`** (CLI single-binary se cuenta como edición separada).
- Descripción enriquecida con síntomas concretos (disco 100%, %TEMP%, etc.) y filosofía del producto ("diagnóstico primero, intervención después").

### `api/v1/projects.json` (reajuste RootCause al repo público)

- `url`: `rootcause-landing → rootcause-windows-inspector`.
- `site_url`: actualizado a `/rootcause-windows-inspector/`.
- `release_url`: actualizado al repo principal.
- Nuevo campo `landing_repo` (apunta al repo legacy `rootcause-landing` para referencia).
- Tags ampliados con `Rust edition 2024`, `Windows 10/11`, `CLI single-binary`, `rootcause.exe`, `SHA256SUMS`.

### Verificación HEAD 200 (RootCause migración)

11/11 URLs nuevas con HEAD 200. `rootcause-landing/` ya retorna 404 (esperado tras la migración).

---

## 2026-06-19 (VII) — RootCause incorporado como producto (override autorizado)

El usuario autorizó explícitamente esta sesión: "te autorizo que agreggues root cause como producto". Esta autorización **sobreescribe la regla 9 de CLAUDE.md** ("RootCause es permanentemente oculto — no mencionarlo en ningún output público") solo para este cambio. La regla en CLAUDE.md sigue intacta — el usuario decidirá si la actualiza/elimina en otro momento.

### Card agregada en `#productos` (primera posición)

- **RootCause · Windows Inspector v0.11.0** — Diagnóstico forense Windows escrito en Rust, ETW · WPR.
- 4 ediciones: GUI Desktop (Setup .exe v0.9.0), CLI-only (Portable .zip), PowerShell Module (.psm1), VS Code Extension (.vsix).
- Landing: `/rootcause-landing/` (repo público).
- Botones: Landing + Portable .zip (v0.11.0) + Setup .exe (v0.9.0) + VS Code .vsix + Todas las ediciones.
- URLs verificadas con HEAD 200.

### `api/v1/projects.json` (entrada RootCause inicial)

- Nueva entry RootCause con `category: tooling`, `editions_count: 4`, tags incluyendo todos los formatos de release.

`#productos` queda con **8 cards** (RootCause + los 7 previos).

> Nota: el repo principal `rootcause-windows-inspector` es privado; el card apunta al repo público `rootcause-landing` donde están publicadas las releases del producto.

---

## 2026-06-19 (VI) — quitar card "Portfolio App" de #productos

El propio portafolio (este sitio) listado como producto dentro de su sección de productos es recursivo y confunde al visitante. Se elimina la card. La APK del propio sitio sigue disponible vía la sección `#descargas` y el menú móvil/PWA.

`#productos` queda con 7 cards: Automa, Python DS Program, ChofyAI Studio, Docker Labs, Microsistemas, Unikernel Control Center, GabySQL + Modeler.

---

## 2026-06-19 (V) — nueva sección #productos (descargables: landing + .exe/.zip/.apk)

Auditoría de los repos para detectar landing pages y artefactos descargables. Verificación con HEAD 200 de todas las URLs (landing y direct-download).

### Productos detectados (8 cards)

| Producto | Versión | Landing | Descarga directa |
|---|---|---|---|
| Automa · PC Orchestrator | v0.2.1 | `/automa-pc/` | `Automa-Setup-v0.2.1.exe` |
| Python Data Science Program | v3.8.0 | `/python-data-science-program/` | `.exe` + `.zip` portable + `.apk` |
| ChofyAI Studio | v0.5.1 | `/chofyai-studio/` | — (sin releases todavía) |
| Portfolio App (este repo) | v2.2.0 | este mismo sitio | `portfolio-app-v2.2.0-debug.apk` |
| Docker Labs Control Center | v1.5.0 | — | `docker-labs-setup-1.5.0.exe` |
| Microsistemas | v1.1.0 | — | `microsistemas-v1.1.0.zip` |
| Unikernel Control Center | v1.0.0 | — | `UnikernelControlCenter-1.0.0-win-x64-setup.exe` |
| GabySQL + Modeler | engine v0.2.0 / modeler v0.1.0 | — | `gabymodeler_0.1.0_x64-setup.exe` + `gabysql-v0.2.0-windows-x86_64.zip` + builds macOS arm64 / Linux x86_64 |

### Cambios en `index.html`

- Nueva sección `<section id="productos">` insertada ANTES de `#proyectos` (orden: hero → resultados → evolución → **#productos** → #proyectos → #demos → …).
- 8 cards con: título + tag de versión/plataforma · descripción en 6 idiomas · chips de plataforma · botones (Landing si existe + Descarga directa `.exe/.zip/.apk` + Release + GitHub).
- Botones usan `/releases/latest/download/<asset>` para que sigan funcionando al publicar nuevas versiones (gabysql excepción: engine apuntando a `v0.2.0` específico porque `/latest` resuelve a Modeler `desktop-v0.1.0`).
- Menú de navegación: nuevo link "Productos / Products / Produtos / Prodotti / Produits / 产品" antes de "Proyectos" (6 idiomas).

### Verificación HEAD 200 (productos)

11/11 URLs probadas con `curl -sIL -o /dev/null -w "%{http_code}"`:

- 3 landings → 200
- 8 direct downloads → 200 (incluido fix gabysql usando ruta específica v0.2.0 en lugar de `/latest`)

---

## 2026-06-19 (IV) — social-bot-scheduler: Release v4.3.1 incorporada

El usuario publicó los tags faltantes en `social-bot-scheduler`. Estado actualizado:

- `v4.3.1` (2026-06-19) — Supply-chain hardening (npm → pnpm v11)
- `v4.3.0` (2026-06-19) — Master Dashboard interactivo
- `v4.2.0` (2026-06-19) — Auditoría de seguridad de 8 capas
- `v2.2.0` (2026-01-26) — release previa

### Cambios (social-bot-scheduler)

- `api/v1/projects.json`: `version: v4.3.0 → v4.3.1`, `name: "Social Bot Scheduler v4.3 → v4.3.1"`, descripción enriquecida con los hitos de v4.2/v4.3/v4.3.1, nuevo campo `release_url`.
- `index.html` (card social-bot): nuevo botón `Release v4.3.1` entre `GitHub` y `README`. URL verificada (HEAD 200).

Cierra el caso pendiente del commit anterior.

---

## 2026-06-19 (III) — verificación de enlaces + botones Release/Commits

Auditoría completa de los 14 repos enlazados desde `index.html`:

- **14/14 repos existen** (200 OK vía `gh api`).
- **8 repos tienen releases publicadas**: automa-pc (**v0.2.1** — release del 19-jun), docker-labs (v1.5.0), gabysql (desktop-v0.1.0), microsistemas (v1.1.0), python-data-science-program (v3.8.0), social-bot-scheduler (v2.2.0 — único tag), unikernel-labs (v1.0.0), `.github.io` (v2.2.0).
- **5 repos sin releases**: chofyai-studio, claude-skills-toolkit, langgraph-realworld, mcp-ollama-local, problem-driven-systems-lab, proyectos-aws.

### Cambios aplicados en `index.html`

Botón nuevo por cada card del bloque `#proyectos` (los 13 URLs nuevos verificados con HEAD 200):

| Card | Botón nuevo |
|---|---|
| microsistemas | Release v1.1.0 |
| docker-labs | Release v1.5.0 |
| proyectos-aws | Commits |
| langgraph-realworld | Commits |
| mcp-ollama-local | Commits |
| unikernel-labs | Release v1.0.0 |
| chofyai-studio | Commits |
| problem-driven-systems-lab | Commits |
| claude-skills-toolkit | Commits |
| gabysql | Release desktop-v0.1.0 |
| automa-pc | Release v0.2.1 (entre GitHub y Sitio) |
| python-data-science-program | Release v3.8.0 |

### Bump automa-pc v0.2.0 → v0.2.1

- `api/v1/projects.json`: `version: v0.2.1` + nuevo campo `release_url`.

### social-bot-scheduler — caso pendiente

El repo tiene solo `v2.2.0` (2026-01-26) como tag/release público, pero el portfolio (y el repo mismo internamente) reportan v4.3.0. **No se agrega botón Release todavía** — quedó task spawned para que el usuario publique el tag v4.3 en el repo correspondiente. Hasta entonces el card mantiene solo `GitHub` + `README`.

---

## 2026-06-19 (II) — agregar Automa · PC Orchestrator

Repo nuevo detectado tras auditoría adicional de `gh repo list` (no estaba en la primera pasada). Incorporación quirúrgica sin tocar el resto.

- `api/v1/projects.json`: nueva entrada **Automa · PC Orchestrator v0.2.0** (category `tooling`, `flows_count: 20`, `tests_count: 115`) — Python 3.10+, Playwright (headless/visible), pywebview + PyInstaller, SQLite historial, OCR/visión, uv packaging, instalador Windows firmado, local-first.
- `index.html`: nuevo `<article class="card project">` con descripción en 6 idiomas (ES/EN/PT/IT/FR/ZH), pills y dos acciones (GitHub + Sitio `vladimiracunadev-create.github.io/automa-pc/`). Insertado antes de Python Data Science Program.
- `scripts/generate-portfolio.py`: bullet Automa añadido en cada uno de los 6 bloques de idioma (preservando los separadores `:`, `:` con espacio inicial, y `：`).
- `scripts/generate-all-languages.py`: bullet Automa añadido en los bloques `projects` y `projects_ats` + entrada `"automa"` en el mapa `PROJECTS_URLS`.
- PDFs regenerados: 12 CVs (cv-reclutador × 6 + cv-ats × 6) + 6 portafolios. Carta de recomendación y declaración de logros no requieren cambio (no enumeran proyectos).

Repos públicos descartados de esta incorporación:

- `retail-sales-analysis` (2026-06-18): descripción "Proyecto Skillnest" sugiere ejercicio de curso, no pieza de portafolio.
- `rootcause-landing` (2026-04-29): aunque público, menciona RootCause — bloqueado por **regla 9 de CLAUDE.md** ("RootCause es permanentemente oculto — no mencionarlo en ningún output público").

---

## 2026-06-19

Actualización integral del portafolio (skill `portfolio-full-update`) — sincroniza el sitio, la CV Data API, los 30 PDFs y la documentación con el estado real de los repositorios al 19-jun-2026.

### chore(api): refresh dates + reflejar deltas de repos

- `api/v1/meta.json`, `profile.json`, `experience.json`, `projects.json`, `skills.json`, `artifacts.json` → `generated_at: 2026-06-19`.
- `data/resume.json` → `generated_at: 2026-06-19`.

### feat(projects): incorporar versiones y métricas confirmadas vía auditoría de repos

- **microsistemas v1.1.0** (CapacitySim Pro): `tools_count: 11 → 12`, agrega `katas_count: 195`, `technologies_covered: 67`.
- **chofyai-studio v0.5.1** (antes "Fase 4"): soporte experimental Windows + NVIDIA GPU, `pnpm + SHA-512 lockfile`, `.dmg releases`, descargas guiadas con progreso.
- **problem-driven-systems-lab**: `operational_cases: 12 → 60` (12 desafíos × 5 stacks: PHP 8 · Python · Node.js · Java 21 · .NET 8), dashboards con métricas en tiempo real, AWS_MIGRATION.md con cost estimates.
- **claude-skills-toolkit**: `skills_count: 7` con tags completos (security-audit, yaml-control, md-lint-fix, docker-cleanup, docker-compose-doctor, pre-push-guard, web-snap).
- **gabysql v0.2.0** + desktop-v0.1.0 (Fase 3): cost-based optimizer, SAVEPOINT/ROLLBACK TO, sesiones HTTP cross-request, fuzzing 503.8M queries (zero panics), 828 tests passing.
- **python-data-science-program v3.8.0**: `classes_count: 197 → 232`, app Windows nativa PySide6+Qt+kernel Jupyter, app Android Expo SDK 51, 232 PDFs + 232 PPTX generados, categoría → `education`.
- **mcp-ollama-local**: blueprint AWS migration (`docs/aws-migration.md`), supply-chain scanning (Semgrep, CodeQL, SBOM).

### feat(skills): nuevos elementos de stack

- `frontend`: Tauri + React, PySide6 / Qt Desktop, Expo SDK 51 (Android), pnpm (corepack).
- `security`: grype, Semgrep, CodeQL, Bandit, detect-secrets, TruffleHog, SBOM, OSV/KEV/EPSS scanning, SHA-512 lockfile verification.
- `data`: GabySQL (embedded Rust, WAL, cost-based optimizer), parser fuzzing.

### feat(site): index.html refleja deltas en 6 idiomas

- `buildDate: 2026-05-21 → 2026-06-19`.
- Hero "Pilares Técnicos Consolidados" (6 idiomas): "11 microsistemas → 12 microsistemas" + nuevo "60 casos operativos en Problem Driven Systems Lab (12 × 5 stacks)".
- Card Problem Driven Systems Lab (6 idiomas): "12 casos reales en 5 stacks" → "12 desafíos × 5 stacks = 60 casos operativos" + métricas en tiempo real + cost estimates.
- Card Python Data Science Program (6 idiomas): "197 clases" → "232 clases" + PySide6+Qt+Jupyter + Expo SDK 51 + "232 PDFs + 232 PPTX".
- Pills: "197 clases" → "232 clases" + PySide6 + Android.
- Card IA Agéntica (6 idiomas): ChofyAI Studio "Fase 4 macOS" → "v0.5.1 macOS + soporte experimental Windows + NVIDIA GPU + pnpm + SHA-512 lockfile" + blueprint AWS migration en MCP+Ollama.

### feat(docs+seo): README, llm.txt, sitemap.xml

- `README.md` pilar 6: Python Data Science Program v1.1 → v3.8.0 (232 clases, PySide6+Qt+Jupyter, Expo SDK 51), ChofyAI Studio Fase 4 → v0.5.1 (Windows + NVIDIA GPU, pnpm + SHA-512).
- `README.md` pilar 7: LangGraph v4.2 (25 / 10 backends) → v4.15 (25/25 cobertura 100%); MCP+Ollama Local con Semgrep + CodeQL + SBOM + blueprint AWS migration.
- `llm.txt`: párrafo "About" reescrito (14 AWS cases, LangGraph v4.15 25/25, Problem Driven 60 operational cases, Python Data Science 232 lessons, GabySQL v0.2 828 tests).
- `llm.txt` y `sitemap.xml`: `lastmod / Last Updated → 2026-06-19`.

### chore(pdfs): backup + regeneración de los 30 PDFs (5 docs × 6 idiomas)

- `[BACKUP] assets/backups/2026-06-19/*.pdf` — copia íntegra de los 30 PDFs previos antes de la regeneración.
- Scripts actualizados (`generate-all-languages.py`, `generate-portfolio.py`) con los nuevos conteos:
  - "Python Data Science Program — 197 clases" → "232 clases en 9 partes [...] app de escritorio Windows nativa (PySide6 + Qt + kernel Jupyter) + app Android (Expo SDK 51). 232 PDFs + 232 PPTX generados".
  - "Problem Driven Systems Lab — 12 casos reales [...]" → "12 desafíos × 5 stacks = 60 casos operativos".
- Regeneración exitosa: cv-reclutador × 6, cv-ats × 6, portafolio × 6, declaracion-logros-validacion × 6, carta-recomendacion_sin_firma × 6.

### Estructura preservada

Conforme a la regla 2026-05-22 ("preservar estructura aprobada, solo actualizar contenido"): el layout, las columnas, la paleta y el orden de secciones de los CVs reclutador/ATS se mantienen idénticos. Sólo se actualizó el contenido enumerado arriba.

### No incorporado (descartado por sospecha de misread del agente)

- "social-bot-scheduler v4.3 → v2.2.0": preservado v4.3.0 actual hasta verificación manual del usuario (la regresión de versión major no concuerda con el patrón de versionado del repo).
- "proyectos-aws 14/15 → 2/11 operativos": preservado 14/15 hasta verificación (probable lectura de pestaña/README desactualizado).

---

## 2026-05-22

Sesión exhaustiva de auditoría + rediseño + enriquecimiento de los CVs reclutador (6 idiomas). Estructura aprobada visualmente por el usuario tras revisión PDF a PDF.

### feat(cv-reclutador): rewrite EXPERIENCIA con suite real de productos CEIS + métricas verificadas

El bloque EXPERIENCIA del cv-reclutador era genérico ("Desarrollo, mantención y evolución de plataforma…") y no reflejaba la riqueza real del período en Fundación CEIS Maristas, contradiciendo lo que dicen la carta de recomendación y la declaración de logros. Rewrite completo en los 6 idiomas:

- **Cargo combinado**: "Arquitecto de Software · Analista y Desarrollador Full-Stack" (mezcla la autotitulación con el cargo oficial de la carta de recomendación).
- **Fecha precisa**: "mayo 2011 — octubre 2025" (antes "2011-2025"; ahora coincide con la carta).
- **5 bullets densos** que reemplazan los 5 genéricos previos:
  1. **Suite de productos**: PCA (aprendizaje), Baterías Psicoeducativas (desarrollo social/personal), Batería Online (plataforma online), más mailing institucional, LimeSurvey y WordPress.
  2. **Métricas verificadas**: 80% mejora reportes/carga Batería Online · 90% menos fricción atención clientes (2020-2025) · 45% optimización DB/código · hasta 5 frentes concurrentes.
  3. **Pandemia 2020**: migración de servicios presenciales a online en tiempo breve (citado en carta de recomendación).
  4. Modernización PHP 5.4 → 8.2+, refactor módulos críticos, traslado de lógica a JavaScript, eliminación de duplicidades en DB.
  5. Mailing masivo (PHP + Constant Contact) y **adopción interna de IA (2024-2025)** para análisis y resolución de problemas técnicos.

NO se incluyen en el CV (por decisión deliberada, ver discusión de sesión): datos de contacto del referee (mejor práctica internacional: solo "disponible a solicitud" — además el link a la carta ya lo cubre) ni razón de salida (contenido defensivo que pertenece a entrevista, no a CV).

### feat(cv-reclutador): mejoras de contenido en header, idiomas y referencia a logros

- **Subtítulo más corto y posicionado** (6 idiomas, en `subtitle_rec` + `subtitle_ats`):
  - Antes: "Arquitecto de Soluciones | Senior Full-Stack | Modernización, Automatización e IA Aplicada"
  - Ahora: "Arquitecto de Software · 14 años modernizando plataformas críticas con IA aplicada"
- **Línea de inglés reformulada** (6 idiomas, en `language_skill`):
  - Antes: "Inglés: intermedio en lectura; básico en escritura y conversación." (red flag para roles internacionales)
  - Ahora: "Inglés técnico: lectura fluida (documentación, código, papers, IA tooling). Conversación: básica, en mejora activa."
- **Referencia inline a logros**: al final de la línea `Tecnologías:` se añade un link italica azul `→ Métricas y logros cuantificados del periodo CEIS Maristas` apuntando a `declaracion-logros-validacion{suffix}.pdf` (label per-idioma vía nuevo campo `exp_logros_label`). Implementado en `build_recruiter_section` como concatenación a `exp_tech` para no añadir párrafo extra (preserva conteo de páginas).

### fix(cv-reclutador): layout 2-columnas estable + 4 páginas en los 6 idiomas

El layout aprobado por commit `9dab81c` estaba roto visualmente: el `main_frame` desbordaba a la sidebar en pág 1 y el sidebar (CONTACTO/SKILLS/EDUCACIÓN/IDIOMAS) terminaba ocupando una página propia (pág 2). Total 5 páginas, layout 2-columnas no se cumplía.

Causa: estilos demasiado holgados en `recruiter_styles()` (`fontSize=9.2, leading=12.5`) sumados al volumen del main (12 proyectos + experiencia + trayectoria previa + formación). El `FrameBreak()` quedaba inalcanzable dentro de pág 1.

Fix en `scripts/generate-unified-cv.py:47-106` (`recruiter_styles`): reducción gradual de fontSize/leading/spaceBefore/spaceAfter — bullet 8.5pt → 8.0pt, leading 11.5 → 10.5, heading 11 → 10.5, tech 8 → 7.5, spaceBefore heading 5 → 4. Sumado al rewrite del bloque EXPERIENCIA (bullets más densos pero más informativos), el main entero entra en su frame y el sidebar fluye correctamente al lado en pág 1.

Resultado: los 6 PDFs tienen 4 páginas (recruiter 2-col → transición → ATS 2 págs), sidebar a la izquierda con fondo gris, FORMACIÓN al pie de la columna principal.

### feat(generate-unified-cv): soporte de fuente CJK para chino

Antes, los caracteres chinos se renderizaban como cuadros ■ porque ningún estilo registraba fuente CJK (Helvetica no tiene glifos). Fix:

- Registro de `UnicodeCIDFont("STSong-Light")` (incluida en ReportLab, sin fuente externa requerida) al import de `generate-unified-cv.py`.
- Helper `_apply_cjk(styles_dict)` que swap-ea `fontName` a `STSong-Light` en todos los estilos del dict.
- `UnifiedCV.__init__` ahora acepta `lang="es"` y guarda `self.lang` (tras `BaseDocTemplate.__init__`, que lo reseteaba si se asignaba antes — bug encontrado mediante monkey-patching).
- `_draw_recruiter_page` usa CJK para el header drawing (canvas-level) cuando `self.lang == "zh"`.
- `build_recruiter_section`, `build_transition_section`, `build_ats_section` reciben `lang` y aplican `_apply_cjk` al crear sus estilos.
- `build_cv` (ATS standalone) también acepta `lang` y aplica CJK condicional.

Resultado verificado: `cv-reclutador-chinese.pdf` y `cv-ats-chinese.pdf` ahora renderizan chino real (`概述`, `主要经验`, `技能`, etc.) con 0 cuadros ■.

### fix(cv-reclutador): SKILLS solo en sidebar izquierda + restaura FORMACIÓN Y ACTIVIDAD RECIENTE

Revertido el hijack del bloque `h_training` en `scripts/generate-all-languages.py:813-815` introducido por commit `9dab81c`. Aquel cambio reemplazó el contenido de "FORMACIÓN Y ACTIVIDAD RECIENTE" en la columna derecha por una **duplicación** del bloque SKILLS — violación regla #1 CLAUDE.md (nunca destruir, solo integrar).

- `make_rmain()` vuelve a usar `h_training=T["h_training"]` y `training=T["training"]`.
- SKILLS queda únicamente en la sidebar izquierda (`make_sidebar`, posición correcta tras `contact_links`).
- FORMACIÓN/ACTIVIDAD RECIENTE recupera sus bullets originales.

### fix(cv-chino): limpieza de bugs preexistentes en bloque `zh`

- `ats_experience`: 5 líneas huérfanas mezcladas (strings en español + tuple mal formada) — eliminadas.
- `projects_rec`: cerraba con 2 tuples `("texto", "key")` cuando la lista esperaba strings — se filtraban como `('Claude Skills Toolkit…', 'claude')` literal en el PDF. Eliminadas.
- Indentación de cierres `],` corregida.

### fix(content): emoji huérfano y texto duplicado en bullets de proyectos

- **Gabysql**: `️` (variation selector-16) huérfano antes de "GabySQL" — el emoji original se había perdido en algún round-trip de edición, dejando solo el modificador que renderizaba como ■. Eliminado en las 10 ocurrencias (`projects_rec` × 6 langs + `projects_ats` × 6 langs… equivalente).
- **Python Data Science Program**: el texto se duplicaba literalmente — "Python Data Science Program — Python Data Science Program · 197 clases…". Acortado a "Python Data Science Program — 197 clases en 9 partes: Python, ML, Deep Learning, MLOps, ingeniería de datos. Lab Flask + apps Windows/Android". 7 ocurrencias.
- **doc_links bullet**: cambiado de `•` a `<b>→</b>` para distinguir visualmente "Ver declaración de logros" / "Ver carta de recomendación" de los bullets de proyectos en pág 1 (antes parecían 2 proyectos más).

### chore(repo): protocolo de backups + integridad binaria + huérfanos

- **Backup obligatorio**: `assets/backups/2026-05-22/` con los 13 PDFs CV pre-sesión (regla #2 CLAUDE.md). Incluye las 6 variantes de `cv-ats*` y `cv-reclutador*` + el huérfano `cv-reclutador-ats.pdf`.
- **Archivo huérfano movido**: `assets/cv-reclutador-ats.pdf` (66 KB, PDF 1.7, marzo 2026, no referenciado en HTML/JS/JSON, fuera del naming pattern) → `assets/no_aplica/cv-reclutador-ats.pdf` (carpeta gitignored, no se publica en API).
- **`.gitattributes` creado**: marca `*.pdf *.png *.jpg *.woff* *.zip` etc. como `binary` para evitar la conversión LF↔CRLF que Git estaba intentando aplicar a los PDFs en Windows (warnings reales detectados; riesgo de corrupción cross-platform).
- **`.gitignore`**: añadido `__pycache__/` y `*.py[cod]` (faltaban; el caché de bytecode estaba apareciendo en `git status`).

### docs

PDFs regenerados: 12 PDFs CV (6 reclutador + 6 ATS), 4 páginas cada reclutador, layout 2-columnas con sidebar a la izquierda, CJK funcional para chino.

**Follow-up pendiente** (no abordado en esta sesión): los otros 3 generators de PDFs en chino (`generate-portfolio.py`, `generate-achievements-statement.py`, `generate-recommendation-letter.py`) tampoco registran fuente CJK. Si se abren las versiones `-chinese.pdf` de portafolio, declaración y carta, los caracteres seguirán como ■. Aplicar el mismo patrón es trabajo separado.

## 2026-05-21

### fix(content): eliminar residuos del repo renombrado python-data-science-bootcamp

Auditoría exhaustiva tras detectar incoherencias remanentes. El repo fue renombrado a `python-data-science-program` pero quedaban 25+ menciones del nombre viejo en archivos vivos:

- `scripts/generate-portfolio.py`: 6 entradas "Python Data Science Bootcamp" eliminadas (× 6 idiomas en listas de proyectos del PDF portafolio). `project_link_labels.python`: "Bootcamp" → "Program" en los 6 idiomas.
- `scripts/generate-all-languages.py`: 12 entradas eliminadas (6 reclutador + 6 ATS, × idiomas). `PROJECTS_URLS.python`: URL `/python-data-science-bootcamp` → `/python-data-science-program`.
- `api/v1/experience.json`: línea "Python Data Science Bootcamp v1.1.0: expansión a 31 clases…" reemplazada por "Python Data Science Program: 197 clases en 9 partes…".
- `data/repo-scores.json`: entrada `python-data-science-bootcamp` eliminada del caché.
- **PDFs regenerados**: 12 CVs + 6 portafolios (× 6 idiomas), ahora sin contaminación.

Validación: `grep -nE "Python Data Science Bootcamp|python-data-science-bootcamp" scripts api index.html styles.css` → **0 hits** en archivos vivos. Solo persisten en CHANGELOG histórico y backups (`assets/backups/`), donde es correcto.

`pnpm test` 51 PASSED / 0 ERRORS, `pnpm run lint:md` 0 errors.

### style(proyectos): jerarquía visual hero/secondary + reducción de pills (-32%)

Sección `#proyectos` rediseñada para reducir sobrecarga visual sin perder contenido.

- **Hero cards (5)** sin `data-min-level` — siempre visibles, con border-left accent: Batería Online, Cloud Portfolio AWS, LangGraph Agentic Resilience, MCP Ollama Local, Docker Labs, Social Bot Scheduler. Cards bandera con tamaño/peso original.
- **Secondary cards (7)** con `data-min-level="1"` — compactas (padding 12px, h3 0.95em, pills 11px): Microsistemas, Unikernel Labs, ChofyAI Studio, Problem-Driven Systems Lab, Claude Skills Toolkit, Python Data Science Program.
- **Supplementary (1)** con `data-min-level="2"` — solo en vista Profundo: GabySQL.
- **Eliminada** card duplicada `Python Data Science Bootcamp` (repo renombrado a `-program`).
- **Pills reducidos de 79 → 54** (-32%): cada card ahora tiene 3-5 pills priorizando stack + diferenciador. Ejemplos: AWS 8→5, Unikernel 7→4, Problem-Driven 7→5 (ahora reflejan los 5 stacks PHP/Python/Node/Java 21/.NET 8 + AWS_MIGRATION).
- **CSS añadido** en `styles.css`: selectores `.card.project:not([data-min-level])` para hero y `.card.project[data-min-level="1"|"2"]` para compactas (padding, h3, p, .pill, .chips, .actions .btn).

Validación: `pnpm test` 51 PASSED / 0 ERRORS, `pnpm run lint:md` 0 errors.

### feat(sync): detecciones de auditoría profunda en el dry-run + bump langgraph v4.15

Tres detecciones nuevas en `scripts/sync-portfolio.py` que eliminan el principal "ciego" del flujo automático:

- `detect_stale_projects()` — repos en `projects.json` cuyo URL ya no existe en GitHub público (renombrados, eliminados o vueltos privados).
- `detect_version_drift()` — compara `version` en JSON contra el primer `vX.Y.Z` del README real (primeras 60 líneas). Detectó automáticamente que langgraph saltó a v4.15.0 mientras estaba a v4.14.0.
- `detect_stale_pushes()` — repos con push <=7 días que pueden tener features nuevas no reflejadas en la descripción corta.

Integradas en `main()` como parte del reporte de dry-run. Documentadas en `.agents/skills/sync-portfolio/SKILL.md`.

**Bump langgraph v4.14 → v4.15.0** (release de hardening de seguridad: 4 critical fixes inline, `shared/lgrw_common/` canónico, `python-jose` → `joserfc`, CI extendido a los 25 casos):

- `api/v1/projects.json`: name `v4.14` → `v4.15`, version `v4.14.0` → `v4.15.0`, tags + joserfc/CodeQL/shared/lgrw_common/Security Hardening v4.15.
- `index.html`: 6 idiomas × múltiples ubicaciones — `LangGraph v4.14` → `v4.15`.
- `scripts/generate-{portfolio,all-languages}.py`: idem.

### profile README: pasada completa de coherencia (commits `f888276` + `9e0a14c`)

Auditoría exhaustiva de TODAS las menciones de versión y stack:

- Stack en header: + `Java 21 · .NET 8` (presente en problem-driven-systems-lab).
- Avance #6 "IA aplicada": `10 backends operativos` → `25/25 backends operativos (cobertura 100%, v4.15.0)`.
- Card Social Bot Scheduler: title `v4.2.0` → `v4.3.0`.
- Card LangGraph RealWorld: title + body — `v4.2.0 · 10 backends` → `v4.15.0 · 25/25 backends · cobertura 100%`, + streaming NDJSON, + cadena de custodia SHA-256, + release v4.15 hardening adversarial (`shared/lgrw_common/`, `python-jose` → `joserfc`).
- Card Problem-Driven Systems Lab: title `12 casos · multi-stack` → `12 casos · 5 stacks (PHP 8 · Python · Node · Java 21 · .NET 8)`. Body con primitivas concretas de Java 21 (`ConcurrentHashMap`, `CompletableFuture.orTimeout`) y .NET 8 (`ConcurrentDictionary`, `CancellationTokenSource`). + plan **AWS_MIGRATION.md** (ECS Fargate · Lambda · EKS) con mapping explícito a SECURITY.md.
- Ruta D "Si tengo 10 minutos": `10 backends operativos` → `25 backends operativos (cobertura 100%): casos 01-25`.
- Rol "AI Orchestration Engineer": LangGraph `v4.14.0` → `v4.15.0` (eliminada referencia stale tras bump).
- Card Python Data Science Program: eliminada referencia a `python-data-science-bootcamp v1.1 (31 clases)` (repo renombrado, mantener limpia la línea).
- Footer: `Última actualización: 2026-05-02` → `2026-05-21`.

### profile README (vladimiracunadev-create): cleanup + enriquecimiento

- Eliminada entrada `Python Data Science Bootcamp v1.1.0` (repo renombrado a `-program`).
- Reescritas con detalle técnico real las 3 secciones nuevas: Claude Skills Toolkit (12 capas explicadas), GabySQL (Rust + WAL + single-file engine), Python Data Science Program (197 clases en 9 partes + Flask + Windows + Android).
- Sección "Expansión natural — cargos asumibles": LangGraph v4.2.0 → v4.14.0 (luego v4.15.0 en commit subsiguiente), Social Bot v4.2 → v4.3, Technical Trainer ahora cita python-data-science-program / 197 clases.
- Commit remoto: `1ab243c4f0`.

### deep-audit: versiones, features y rebrands no detectados por el dry-run

Auditoría profunda manual sobre READMEs y releases reales de cada repo. Cierra brechas entre el estado vivo de los repos y el portafolio.

**api/v1/projects.json:**

- `LangGraph · Agentic Resilience v4.2` → `v4.14`; `version: v4.2.0` → `v4.14.0`; `operational_cases: 10 → 25`; `demos_count: 25`.
- `Social Bot Scheduler v4.2` → `v4.3`; `version: v4.2.0` → `v4.3.0` (alineado con el badge actual del README).
- `Unikernel Labs · Control Center`: `version: v1` añadido; tags ampliados con kraft, QEMU/KVM, .NET, Launcher, Low-latency, High-performance.
- `Problem Driven Systems Lab`: descripción reescrita a "12 problemas reales en 5 stacks (PHP 8 · Python · Node.js · Java 21 · .NET 8)" con Dashboards Interactivos por caso, patrones (Adapter, Strangler, Circuit Breaker, LRU, Cancellation) y plan AWS_MIGRATION.md (ECS Fargate · Lambda · EKS). Tags ampliados.
- Eliminada entrada duplicada `Python Data Science Bootcamp v1.1` (el repo fue renombrado a `python-data-science-program`, que ya está presente).

**api/v1/profile.json:**

- `summary`: "10 backends LangGraph operativos" → "25/25 backends LangGraph operativos (cobertura 100%, v4.14.0) con auditoría de seguridad de 8 capas y cadena de custodia SHA-256".

**index.html (6 idiomas cada item):**

- Sección "Estándares Consolidados" — todas las referencias `LangGraph v4.2` → `v4.14`; `Social Bot v4.2` → `v4.3` en 6 idiomas.
- Card `Problem Driven Systems Lab`: descripción reescrita con 5 stacks (PHP 8, Python, Node.js, Java 21, .NET 8), Dashboards Interactivos UI, patrones (Adapter/Strangler/Circuit Breaker/LRU/Cancellation), AWS_MIGRATION.md (ECS Fargate/Lambda/EKS).
- Card `Unikernel Labs · Control Center`: descripción amplificada a "Unikernel Control Center v1" con kraft + QEMU/KVM, Dashboard REST en localhost:9091 y Launcher .NET WinForms. Pills ampliados (kraft, QEMU/KVM, .NET).

**scripts/generate-*.py:**

- `generate-portfolio.py`: 5 idiomas + ZH — `LangGraph v4.2 + Ollama, 25 casos / 10 operativos` → `LangGraph v4.14 + Ollama, 25/25 backends operativos (cobertura 100%)`.
- `generate-all-languages.py`: 6 idiomas — `LangGraph v4.2 (25 casos / 10 operativos…)` → `LangGraph v4.14 (25/25 backends operativos, cobertura 100%…)`.
- 18 PDFs regenerados (12 CV ATS/Reclutador + 6 Portafolios).

**Validación:** `pnpm test` 51 PASSED / 0 ERRORS · `pnpm run lint:md` 0 error(s).

### sync-portfolio (automático — 2026-05-21)

- `api/v1/`: generated_at → 2026-05-21
- Repos nuevos integrados: claude-skills-toolkit, gabysql, python-data-science-program
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 30 PDFs regenerados (5 tipos × 6 idiomas)
- Backup en `assets/backups/2026-05-21/`

### fix(sync): manual post-sync — buildDate + LangGraph 25/25 + grid + traducciones

- `index.html` `buildDate`: 2026-05-01 → 2026-05-21.
- Párrafo "Pilares Técnicos Consolidados" (6 idiomas): `10 backends LangGraph operativos` → `25 backends LangGraph operativos (cobertura 100%)`.
- Card "Stack & arquitectura" (6 idiomas): `LangGraph v4.2 / 25 casos / 10 backends operativos` → `LangGraph v4.14 / 25/25 backends operativos (cobertura 100%)`.
- Card "LangGraph · Agentic Resilience" (6 idiomas): descripción reescrita a `v4.14.0 · 25/25 backends operativos (cobertura 100%, casos 01–25)` con streaming NDJSON, DEMO/LIVE, OAuth2 opt-in, observabilidad LangSmith, /metrics, 8 capas de seguridad, cadena de custodia SHA-256.
- 3 cards nuevas (Claude Skills Toolkit · GabySQL · Python Data Science Program) **movidas dentro del `<div class="grid grid--2">`** (el script las había inyectado fuera, causando layout full-width). Traducciones limpias en los 6 idiomas, sin artefactos de emojis ni dobles espacios. Pills temáticos por proyecto.
- `CHANGELOG.md`: renombrado `### sync-portfolio (automático)` de 2026-04-13 a `### sync-portfolio (automático — 2026-04-13)` para resolver MD024 (duplicate heading).
- `assets/backups/2026-05-21/SESSION-REPORT-2026-05-21.md`: reporte detallado de la sesión.

Validación: `pnpm test` → 51 PASSED · 0 ERRORS; `pnpm run lint:md` → 0 error(s).

## 2026-05-01

### sync-portfolio — auditoría profunda + integración 18 días de avances

Cierre del gap entre 2026-04-13 (último sync con regeneración de assets) y hoy.
12 repos analizados (10 públicos + GitLab `proyectos-aws-gitlab` + portfolio).

**API JSON (api/v1/) — generated_at → 2026-05-01:**

- `projects.json`:
  - AWS: `cases_completed: 11 → 14`, añadido `cert_coverage` (SAA-C03 ~68% / DVA-C02 ~68% / SOA-C02 ~50%), tags +Bedrock +Claude Haiku 4.5 +TruffleHog +detect-secrets
  - LangGraph: `operational_cases: 4 → 10`, version v4.2.0, tags +LangSmith +OAuth2/OIDC +nginx TLS +grype +detect-secrets +Hardening 8 capas
  - Docker Labs: name v1.4 → v1.5, version v1.5.0, tag +Security Hardening
  - Social Bot Scheduler: name → v4.2, version v4.2.0, tags +Trivy +Hardened Runtime
  - Microsistemas: tags +TruffleHog +Trivy +Dependabot +SBOM +Security Hardening 3 fases
  - MCP + Ollama Local: tags +Bandit +pip-audit +Security & Trust Profile
  - ChofyAI Studio: name → Fase 4, version Fase 4, tags +Qwen3-TTS +FaceFusion +AceForge +uv +Disco dual +Empaquetado ad-hoc
  - Problem Driven Systems Lab: tags poblados (PHP 8.3, Python, Node.js, Docker, Prometheus, Grafana, MySQL, 12 casos OPERATIVOS, Observability, Performance), `operational_cases: 12`
  - python-data-science-bootcamp → "Python Data Science Bootcamp v1.1", version v1.1.0, tags poblados (Python, Jupyter Notebook, Data Science, 31 clases, Desktop Windows, Edge WebView2, Android Expo, Google Colab, Security Scan), `classes_count: 31`
- `experience.json` `recent_activity`: reescritura completa — 11 ítems con eventos de alto valor (AWS Caso I Bedrock + Caso O X-Ray, LangGraph v4.2 hardening 8 capas, Social Bot v4.2 Hardened, Docker Labs v1.5, Microsistemas v3.x SBOM, Bootcamp v1.1 31 clases + Desktop + Android, ChofyAI Fase 4, problem-driven 12 OPERATIVOS, MCP Ollama Trust Profile, portafolio i18n)
- `profile.json` `summary`: 11 → 14 casos AWS + GenAI Bedrock + 10 backends LangGraph + Hardening industrial (Trivy, TruffleHog, grype, SBOM, OIDC) + Prometheus/Grafana/X-Ray

**index.html cards × 6 idiomas:**

- LangGraph card (líneas 645–650): "8 backends operativos" → "v4.2.0 · 10 backends operativos (01,02,03,04,05,09,10,13,19,25) · auditoría 8 capas (non-root, 127.0.0.1, grype fail-build, nginx TLS, detect-secrets) · LangSmith · /metrics · OAuth2/OIDC opt-in"
- AWS card (líneas 611–616): "15 casos prácticos AWS (A–O) · gitleaks/tfsec/pre-commit hooks" → "14 completados (incluyendo GenAI Caso I: Bedrock + Claude Haiku 4.5 + Lambda + xray-sdk; Caso O: X-Ray distribuido), 1 proyectado (Caso M Resiliencia/Failover) · Cobertura ~68% SAA-C03 / ~68% DVA-C02 / ~50% SOA-C02 · TruffleHog + detect-secrets"
- `buildDate`: 2026-04-13 → 2026-05-01
- Hero tag (6 idiomas): "Abr 2026 / Apr 2026 / 2026年4月" → "May 2026 / Mai 2026 / Mag 2026 / 2026年5月"

**Scripts PDF:**

- `generate-portfolio.py` (5 idiomas afectados): "LangGraph + Ollama, 25 demos" → "LangGraph v4.2 + Ollama, 25 casos / 10 operativos, auditoría 8 capas, CI/CD hardened"
- `generate-all-languages.py`: subtítulos al día (sin cambios)
- 31 PDFs regenerados (5 tipos × 6 idiomas) por los 4 scripts

**Backups:** `assets/backups/2026-05-01/` — 31 PDFs respaldados antes de regenerar.

**Origen de hallazgos:** dry-run del script + auditoría profunda manual (READMEs vía gh api, GitLab vía API REST, comparación de literales numéricos en JSONs vs realidad).

## 2026-04-29 (2)

### feat: repos recientes — GitLab + forks count

- `app.js` `loadRecentRepos()`: fetch paralelo GitHub + GitLab API; normaliza datos; ordena por fecha; muestra top 12 combinados
- `app.js`: meta-línea actualizada a `★ stars · ⑂ forks · fecha`; badge GH/GL por repo
- `index.html` CSP: añadido `https://gitlab.com` a `connect-src`
- `index.html` repos section: descripción actualizada para mencionar ambas plataformas y los íconos ★/⑂

## 2026-04-29

### feat: integración rol Líder Tecnológico / Tech Lead

- `index.html`: título, meta description, og:title, og:description, twitter:title, twitter:description — añadido "Líder Tecnológico"
- `index.html` hero lead: rol expandido a "Arquitecto de Soluciones · Senior Full-Stack · Líder Tecnológico" en 6 idiomas
- `index.html` hero badges: nuevos pills "👔 Liderazgo Tecnológico" y "📋 Dirección Técnica"
- `index.html` recruiter card: añadido pill "Tech Lead" a identidad principal; párrafo multilingüe sobre rol de Tech Lead para reclutadores
- `index.html` roles#capa2: nueva article card "Líder Tecnológico / Tech Lead" con descripción y chips en 6 idiomas
- `index.html` roles#capa2b: nueva card "Qué tipo de liderazgo tecnológico ofrezco" (data-min-level=1) con 6 bullets en 6 idiomas
- `index.html` roles#capa3: eliminado pill "Tech Lead" (elevado a Capa 2)
- `index.html` roles#capa4: añadido bullet "Liderazgo tecnológico" en primera columna (ES+EN)
- `README.md`: nueva sección "Rol adicional: Líder Tecnológico / Tech Lead"

## 2026-04-13

### rank-repos — ranking automático de repositorios

- `scripts/rank-repos.py`: nuevo script de ranking exhaustivo (100 pts: docs/repro/calidad/obs/actividad/polyglot)
- `data/repo-scores.json`: cache incremental — solo re-analiza repos con pushed_at distinto al cache
- `.agents/skills/sync-portfolio/SKILL.md`: documentación completa del script (criterios, flags, limitación de pinning)
- Ranking actual (top 6 para pinning manual): docker-labs(91) > python-data-science-bootcamp(81) = social-bot-scheduler(81) > mcp-ollama-local(80) > langgraph-realworld(78) > microsistemas(76)
- Limitación documentada: GitHub no expone API pública de pinning; guía de 4 pasos incluida en output del script

### sync-portfolio (automático — 2026-04-13)

- `api/v1/`: generated_at → 2026-04-13
- Repos nuevos integrados: problem-driven-systems-lab, python-data-science-bootcamp
- Cards HTML agregados en `#proyectos` (index.html)
- Scripts PDF y api/v1/projects.json actualizados
- 30 PDFs regenerados (5 tipos × 6 idiomas)
- Backup en `assets/backups/2026-04-13/`

### app.js — forks en Repos recientes

- `app.js`: eliminado filtro `!r.fork` en `loadRecentRepos()` — los forks ahora aparecen en la sección "Repos recientes (auto)"
- Badge visual `⑂ fork` agregado al `repo__meta` para identificar forks
- Slice ampliado de 8 → 10 repos para acomodar mayor volumen

## 2026-04-07

### CV por solicitud — Instructor de Programación y Pensamiento Computacional

- `assets/no_aplica/cv-capacitaciones.pdf`: CV en español, formato visual (no ATS), 2 páginas
  - Generado con `scripts/generate-cv-capacitaciones.py`
  - Responde a solicitud de Ana Matus de la Parra (SkillNest, <amatusdelaparra@skillnest.com>, 08-abr-2026)
  - Incluye: 445+ hrs de relatorías (Centro Europeo 2003–2004, E-syste 2011), proyecto titulación nota 6.7, 14 años plataforma educativa, formación completa
  - NO incluye: RUT, domicilio, pretensión de sueldo, estado civil, fecha de nacimiento
  - En `no_aplica` — no publicar en API ni en assets públicos

### Ampliación de alcance profesional — Instructor de Programación

- `index.html`: nueva card en Capa 2 "Expansión natural" para "Instructor de Programación y Pensamiento Computacional" (6 idiomas)
  - Respaldada por 445+ horas de relatorías reales (Centro Europeo 2003–2004, E-syste 2011)
  - Titulación UTA (nota 6.7): entorno educativo web para niños con Síndrome de Down
- `api/v1/experience.json`: agregadas 2 entradas de Relator Técnico (Centro Europeo 2003–2004 y E-syste 2011) extraídas desde `assets/no_aplica/cv-completo.pdf`

## 2026-04-03

### sync-portfolio (automático) — sesión 2

- Descripciones de proyectos actualizadas en `index.html`, `generate-all-languages.py` y `generate-portfolio.py` (6 idiomas)
- LangGraph: incorpora "Docker por caso" y "CI en GitHub Actions" en todas las variantes
- `api/v1/projects.json`: 8 descripciones sincronizadas desde GitHub
- `scripts/sync-portfolio.py`: agrega detección de cambios en repos existentes (`detect_updated_repos`)
- 30 PDFs regenerados (5 tipos × 6 idiomas)

### sync-portfolio (automático) — sesión 1

- `api/v1/`: generated_at → 2026-04-03
- 30 PDFs regenerados (5 tipos × 6 idiomas)
- Backup en `assets/backups/2026-04-03/`

## 2026-04-03 — Expansión multilingüe

### Expansión multilingüe completa (PT/IT/FR/ZH)

- `index.html`: soporte de 6 idiomas (ES/EN/PT/IT/FR/ZH) en todas las secciones:
  hero, resultados, evolución, proyectos, demos, experiencia, flujo-IA,
  alcance/roles, servicios, descargas, referencias y contacto.
- `styles.css`: sistema de visibilidad CSS extendido a 6 idiomas con reglas
  `display: revert` y `display: block` para elementos en línea y de bloque.
- `app.js`: `resolveLocalizedPdfHref` actualizado — PT/IT usan PDFs en español,
  FR/ZH usan PDFs en inglés.

### Sincronización API v1

- `api/v1/profile.json`: `label` actualizado a "Arquitecto de Soluciones |
  Senior Full-Stack | Modernización Legacy, Automatización e Integración de IA
  Aplicada". `summary` ampliado con los 6 idiomas y repos 2026.
- `api/v1/projects.json`: agregados `unikernel-labs` (PUBLIC) y
  `chofyai-studio` (PUBLIC). Repos privados excluidos.
- Todos los `api/v1/*.json`: `generated_at` actualizado a `2026-04-03`.

## 2026-03-22

### Detección automática de idioma del navegador

- `app.js`: en la primera visita sin preferencia guardada, el idioma se
  detecta automáticamente desde `navigator.language`. Si el idioma del
  navegador está entre los 6 soportados (ES/EN/PT/IT/FR/ZH) se aplica
  directamente; si no, se usa español por defecto. La preferencia manual
  del usuario siempre prevalece (localStorage).

### Skills nuevos — automatización del portafolio

- `build-deploy-zip`: skill + `scripts/build-zip.py` — genera
  `portfolio-bundle-YYYY-MM-DD.zip` con todos los archivos web públicos
  (HTML/CSS/JS, 31 PDFs en 6 idiomas, 6 JSONs api/v1, icons,
  experiencia-3d). Excluye backups, no_aplica, node_modules y archivos
  de desarrollo. Incluye flag `--output` para nombre personalizado.
- `md-lint-fix`: skill + `scripts/fix-md-lint.py` — detecta archivos
  `.md` modificados según git, auto-corrige MD040 (infiere lenguaje del
  bloque por contexto: bash/python/json/yaml/hcl/html/sql/text), aplica
  `markdownlint-cli2 --fix` para MD031/MD032/MD034/MD028, reporta lo que
  requiere intervención manual. Resuelve el patrón recurrente de 15+
  commits de corrección lint en el historial.
- `.gitignore`: `portfolio-bundle-*.zip` excluido del repositorio.

### READMEs de perfil GitHub y GitLab actualizados

- Estructura de roles reorganizada en 3 capas: Identidad principal /
  Expansión natural / Alcance complementario — alineada con el sitio web.
- Nueva sección "Flujo de desarrollo asistido por IA" con tabla de
  herramientas (Claude Code, ChatGPT Plus, Codex, Antigravity, VS Code).
- GitLab: eliminada subsección "Completados y Validados" — todos los
  casos bajo "Completados" en orden secuencial (A→L). Eliminado el
  término (VALIDADO) del monorepo `proyectos-aws-gitlab`.

### Documentación actualizada

- `README.md`: tabla de skills actualizada con `build-deploy-zip` y
  `md-lint-fix`; arquitectura actualizada con `build-zip.py` y
  `fix-md-lint.py`; referencia al ZIP de despliegue.
- `CLAUDE.md`: registrados ambos skills y comando de generación de ZIP.
- `llm.txt`: sección de automatización añadida; fecha actualizada a 2026-03-22.

## 2026-03-19

### Sistema de 6 idiomas — PDFs completos

- Ampliado el sistema de idiomas de ES/EN a **ES/EN/PT/IT/FR/ZH** en toda la web y en todos los documentos.
- Generados 30+ PDFs vía pipeline Python/reportlab: CVs (reclutador + ATS), portafolio, carta de recomendación, declaración de logros — en las 6 variantes.
- Nuevos scripts de generación: `scripts/generate-recommendation-letter.py`, `scripts/generate-achievements-statement.py`, `scripts/generate-portfolio.py`.
- Actualizado `scripts/generate-all-languages.py` con labels traducidos y URLs multilingüe.
- Actualizado `scripts/generate-unified-cv.py`: estilo `link` en el CV reclutador + sección de enlaces a declaración de logros y carta de recomendación, con URLs específicas por idioma, entre PROYECTOS DESTACADOS y FORMACIÓN.

### Enlace dinámico de PDFs en la web

- `app.js`: función `resolveLocalizedPdfHref()` simplificada para resolver 6 idiomas vía `data-pdf-{lang}`.
- `index.html`: atributos `data-pdf-pt/it/fr/zh` añadidos a todos los links de descarga (CV reclutador, CV ATS, carta de recomendación, declaración de logros, portafolio).

### API v1 actualizada

- `api/v1/artifacts.json`: 5 documentos con 6 variantes de idioma cada uno (30 URLs).
- `api/v1/meta.json`: capacidades multilingüe y mapa de sufijos documentados.
- `api/v1/profile.json`, `experience.json`, `projects.json`, `skills.json`: actualizados para reflejar estado real del ecosistema (16 años experiencia, 15 casos AWS, polyglot persistence, agentes IA).

### Documentación

- `README.md`: actualizado a 6 idiomas, nueva sección de scripts, skills system y estado real del ecosistema.
- `cv-data-api.md`: tabla de PDFs expandida a 6 idiomas.
- `llm.txt`: identidad, tech stack y artefactos actualizados a estado 2026-03-19.
- `CLAUDE.md`: creado como fuente de verdad del proyecto (arquitectura, protocolo de backups, ecosistema de repos, reglas).

## 2026-03-11

- Fixed HTML lint coverage so the validation step targets real site files.
- Improved `scripts/build.js` to use local CLI binaries, making CSS and JS minification work in Windows environments where `npx` via PowerShell can fail.
- Expanded the build output to include `llm.txt`, `api/v1/` and `experiencia-3d/` so `dist/` matches the public site more closely.
- Corrected the API manual to distinguish SEO generation from versioned JSON data maintenance.
