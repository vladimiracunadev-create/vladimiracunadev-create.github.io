# CLAUDE.md — Fuente de verdad del proyecto

**Proyecto:** `vladimiracunadev-create.github.io`
**Web:** <https://vladimiracunadev-create.github.io/>
**Última actualización:** 2026-10-26

---

## PRINCIPIO FUNDAMENTAL

> **Nunca destruir. Siempre integrar y complementar.**
> Cualquier archivo a modificar debe tener su versión anterior respaldada antes de tocar una sola línea.

---

## Descripción del proyecto

Portafolio profesional de Vladimir Acuña (Arquitecto de Software / Full-Stack Senior / Polyglot Engineer).
SPA estática en Vanilla HTML/CSS/JS, desplegada en GitHub Pages. Sistema de 22 idiomas, 4 vistas,
PDFs generados por pipeline Python, PWA instalable, y API JSON estática en `api/v1/`.

---

## Mapa de archivos

```text
├── index.html                  # SPA principal — contenido canónico + 4 vistas + PWA
├── app.js                      # i18n, PDF routing multilingüe, lógica de vistas
├── styles.css                  # Estilos principales
├── manifest.webmanifest        # Configuración PWA
├── service-worker.js           # Cache & Offline
├── robots.txt                  # SEO crawlers
├── sitemap.xml                 # Mapa del sitio
├── llm.txt                     # Discoverability para LLMs/AI
├── CHANGELOG.md                # Historial de cambios
├── CLAUDE.md                   # Este archivo — fuente de verdad
├── cv-data-api.md              # Manual de la API JSON
├── servicios/                  # Páginas de servicio con ruta semántica
│   └── auditoria-codigo-ia/    # Auditoría de código generado por IA (22 idiomas)
│       ├── index.html          # La página — 10 secciones, sin data-min-level
│       └── audit-form.js       # Validación + composición del mailto: (sin backend)
├── api/v1/                     # CV Data API estática
│   ├── meta.json               # Metadatos y capacidades
│   ├── profile.json            # Perfil profesional
│   ├── experience.json         # Experiencia laboral
│   ├── projects.json           # Proyectos del ecosistema
│   ├── skills.json             # Habilidades técnicas
│   ├── artifacts.json          # Inventario de 198 PDFs (9 familias × 22 variantes)
│   └── i18n/                   # Perfil y artefactos localizados por idioma
├── assets/                     # PDFs públicos (30+ archivos)
│   ├── og/                     # Tarjetas Open Graph 1200x630 (generadas)
│   └── no_aplica/              # Versiones descartadas — NO publicar en API
├── scripts/                    # Pipeline de generación
│   ├── generate-all-languages.py           # 12 CVs (reclutador+ATS × 22 idiomas)
│   ├── generate-unified-cv.py              # CV unificado base
│   ├── generate-portfolio.py               # Portafolio × 22 idiomas
│   ├── generate-achievements-statement.py  # Declaración de logros × 22 idiomas
│   ├── generate-recommendation-letter.py   # Carta de recomendación × 22 idiomas
│   ├── generate-hoja-de-vida.py            # Hoja de vida genérica × 22 idiomas
│   ├── generate-ats-cv.py                  # CV ATS standalone
│   ├── generate-recruiter-cv.py            # CV reclutador standalone
│   └── generate-og-image.py                # Tarjetas Open Graph 1200x630
├── docs/                       # Guías: RECRUITER.md, BUILD_GUIDE.md, etc.
├── .agents/skills/             # Skills de IA para mantenimiento
├── .github/workflows/          # Pipelines CI/CD
├── apps/                       # Capacitor (Android/iOS)
└── data/                       # resume.json + contrato portfolio-i18n.json
```

---

## Arquitectura técnica

### Sistema de idiomas (22 idiomas)

- **Contrato:** `data/portfolio-i18n.json` define 22 locales, dirección, sufijos, vistas y secciones
- **Catálogo completo:** `data/portfolio-translations.json` contiene 933 textos y 36 atributos para cada uno de los 21 idiomas traducidos; español permanece canónico
- **Fallback:** toda clave ausente usa español sin perder el idioma solicitado
- **HTML:** los atributos inline históricos permanecen compatibles, pero el runtime aplica el catálogo completo para los 22 locales
- **PDFs:** `resolveLocalizedPdfHref(link, lang)` aplica los 22 sufijos sobre el enlace español canónico
- **Rutas:** `/i18n/{locale}/` conserva el locale y redirige a la misma SPA con `?lang={locale}`
- **Estado:** idioma, tema y vista persisten en `localStorage`; `html.lang` y `dir` se actualizan en runtime
- **Documentación:** `docs/i18n/` y `api/v1/i18n/` se generan desde `index.html`, nunca desde el README del perfil

### Sistema de vistas (4 modos)

- `recruiter` (nivel 0): muestra elementos sin `data-min-level` o con `data-min-level="0"`
- `normal` (nivel 1): muestra nivel 0 + 1
- `deep` (nivel 2): muestra todo
- `freelance`: vista curada por `data-freelance-hide`, independiente de la jerarquía 0–2

### PWA & Capacitor

- `manifest.webmanifest` + `service-worker.js` → instalable en desktop y móvil
- `apps/mobile/` → proyecto Capacitor para APK/IPA
- **NUNCA modificar** manifest ni configuración Capacitor sin documentarlo

### Página de servicio: auditoría de código IA

- Ruta: `/servicios/auditoria-codigo-ia/` — pagina propia, **no** una sección de `index.html`
- Usa el mismo `styles.css` y el mismo `app.js` del raíz: **cero dependencias nuevas**
- Mantiene los 22 idiomas con el mismo mecanismo `data-XX`; comparte `#selectLang` y `#btnTheme`
- **No** usa `data-min-level`: es oferta comercial y se ve completa siempre
- El formulario compone un `mailto:` — no hay backend ni servicio de terceros, y la CSP de la
  página no abre ningún host externo
- Puntos de entrada en `index.html`: nav lateral, CTA del hero, sección `#auditoria-ia`,
  tarjeta en `#servicios` y enlace en el footer
- Decisiones, verificaciones y pendientes: `docs/AI_CODE_ASSURANCE.md`

### Tarjetas Open Graph

`assets/og/*.png` son **generadas**, no dibujadas a mano: `python scripts/generate-og-image.py`.
Usan los mismos tokens de color que `:root` en `styles.css`. Si cambia el titular de una
página, hay que actualizar su entrada en `CARDS` y regenerar. Cada página declara
`og:image` + `twitter:image` con **URL absoluta** (los crawlers no resuelven rutas
relativas) y su `og:image:alt`.

### Controles de vista / idioma / tema

Desde 2026-08-27 viven en `.content-controls`, al **tope de la columna de contenido**
(`.shell__main`), no al pie del sidebar. Los ids y `data-*` no cambiaron, así que `app.js`
sigue igual. En escritorio la barra es `sticky`; en móvil es estática para no comerse el
viewport.

### API JSON estática (api/v1/)

- Servida directamente por GitHub Pages — sin servidor
- 6 endpoints: meta, profile, experience, projects, skills, artifacts
- `artifacts.json` contiene las 22 variantes de idioma para cada una de las 9 familias documentales públicas
- Actualizar manualmente tras cambios en PDFs o contenido

---

## Sistema de PDFs (30+ archivos)

| Documento | Script generador | Variantes |
|---|---|---|
| Hoja de Vida (genérica) | `generate-hoja-de-vida.py` | hoja-de-vida{suffix}.pdf × 6 |
| CV ATS | `generate-all-languages.py` | cv-ats{suffix}.pdf × 6 |
| CV Reclutador | `generate-all-languages.py` | cv-reclutador{suffix}.pdf × 6 |
| Portafolio | `generate-portfolio.py` | portafolio{suffix}.pdf × 6 |
| Carta de Recomendación | `generate-recommendation-letter.py` | carta-recomendacion_sin_firma{suffix}.pdf × 6 |
| Declaración de Logros | `generate-achievements-statement.py` | declaracion-logros-validacion{suffix}.pdf × 6 |
| Certificado de Experiencia CEIS | `generate-certificado-experiencia.py` (texto en `data/certificado-ceis.json`) | certificado-experiencia-ceis{suffix}.pdf × 22 (transcripción sin firma; el original firmado NO se versiona) |
| Consulta de Inhabilidades (Registro Civil) | `generate-consulta-inhabilidades.py` | consulta-inhabilidades{suffix}.pdf × 22 (es = original oficial sin alterar; resto = traducciones de cortesía) |

**Regenerar todos:**

```bash
cd C:/portfolio-pages
python scripts/generate-all-languages.py
python scripts/generate-portfolio.py
python scripts/generate-achievements-statement.py
python scripts/generate-recommendation-letter.py
python scripts/generate-hoja-de-vida.py
```

**Generar ZIP de despliegue (para AWS/S3/Amplify/Netlify):**

```bash
python scripts/build-zip.py
# Salida: portfolio-bundle-YYYY-MM-DD.zip (raíz del proyecto)
```

---

## Proyectos en los CV — agrupados por categoría

Los CV (`cv-reclutador`, `cv-ats`) **no listan los 40+ proyectos uno por uno**: el espacio ahí es
crítico. `generate-all-languages.py` los agrupa en 5 categorías (`PROJECT_GROUPS`), con las mismas
familias del README del perfil de GitHub, y enlaza a GitHub y GitLab para el detalle.

- `projects_rec` y `projects_ats` **siguen siendo el inventario** — no tocarlas: son las listas que
  alimenta `sync-portfolio.py`, y `projects_rec` la consume la hoja de vida.
- Al agregar un repo nuevo, categorizarlo en `PROJECT_GROUPS` y darle entrada en `PROJECT_NAMES`
  (nombre corto) y `PROJECT_STACK` (stack, solo tokens técnicos: se leen igual en los 22 idiomas).
- Una clave sin categorizar **no se pierde**: cae en el grupo «Otros». Si aparece ahí, es que falta
  clasificarla.
- Las 4 ediciones de RootCause van diferenciadas (Windows · Mobile · macOS · Web), no colapsadas.

Los demás documentos (portafolio, hoja de vida) sí llevan la lista extensa: ahí el espacio no es
crítico.

---

## Protocolo de backups — OBLIGATORIO antes de modificar PDFs

1. Crear carpeta: `assets/backups/YYYY-MM-DD/`
2. Copiar los archivos originales con sufijo `_vN` (las 22 variantes disponibles)
3. Registrar en `CHANGELOG.md`: `[BACKUP] assets/backups/YYYY-MM-DD/archivo_vN — motivo`
4. NUNCA sobrescribir un backup existente
5. La versión activa siempre está en `assets/`
6. `assets/backups/` es **solo local**: está en `.gitignore` y no se versiona ni se publica (el repo guarda solo archivos vigentes)

---

## Ecosistema de repos

### GitHub (vladimiracunadev-create)

| Repo | Propósito |
|---|---|
| `vladimiracunadev-create.github.io` | Este repo — portafolio web |
| `proyectos-aws` | Mirror/docs de los 15 casos AWS |
| `social-bot-scheduler` | n8n + polyglot persistence (9 lenguajes × 12+ DBs) + observabilidad |
| `docker-labs` | 12 labs integrados con Hub CLI, Prometheus/Grafana, K8s |
| `devtools-learning-suite` (antes `microsistemas`) | 13 microapps web + Hub CLI + servidor MCP |
| `langgraph-realworld` | 25 casos agentes IA con estado tipado |
| `mcp-ollama-local` | IA local: FastAPI + MCP tools + SQLite + K8s |
| `vladimiracunadev-create` | README del perfil GitHub |

### GitLab (vladimir.acuna.dev-group)

| Repo | Propósito |
|---|---|
| `proyectos-aws-gitlab` | Monorepo de 15 casos AWS (11 completados, 4 proyectados) |
| `vladimir.acuna.dev-group` | README del perfil GitLab |

**REGLA:** Solo leer repos externos. Nunca modificar.

---

## Skills de IA disponibles (.agents/skills/)

| Skill | Cuándo |
|---|---|
| `sync-portfolio` | Sincronización completa: audita repos, actualiza JSONs, READMEs, PDFs, hace push |
| `portfolio-full-update` | Cambios en CV, experiencia, proyectos, PDFs |
| `portfolio-consistency-audit` | Detectar contradicciones entre sitio, API, docs, wiki |
| `portfolio-release-guard` | Antes de commit/push — valida lint, build, integridad |
| `portfolio-doc-sync` | Alinear README, docs y wiki tras cambios de código/API |
| `portfolio-seo-llm-maintainer` | Cambios en rutas, metadatos, llm.txt, robots, sitemap |
| `portfolio-mobile-wrapper-check` | Confirmar alineación web/PWA con Android/iOS |
| `portfolio-mobile-direct-build` | Generar APK desde Windows |
| `build-deploy-zip` | Generar ZIP de despliegue para AWS/S3/Amplify/Netlify |
| `md-lint-fix` | Auto-corregir errores MDxxx en archivos .md antes de git push |

---

## Validación

```bash
pnpm test              # Integridad general + equivalencia i18n de 22 locales
pnpm lint              # HTML + Markdown
pnpm build             # Artefacto estático en dist/
```

---

## Reglas que NUNCA se deben violar

1. NUNCA destruir contenido — solo integrar y complementar
2. NUNCA modificar un PDF sin backup previo en `assets/backups/`
3. NUNCA sobrescribir un backup existente
4. NUNCA romper el sistema de 22 idiomas
5. NUNCA tocar la lógica de vistas Reclutador/Normal/Profundo
6. NUNCA modificar manifest PWA ni configuración Capacitor sin documentarlo
7. NUNCA hacer commit sin actualizar CHANGELOG.md primero
8. NUNCA modificar repos externos — solo leerlos
9. RootCause es **público desde 2026-06-20**: el repo `rootcause-windows-inspector` pasó de privado a público y el producto está en el portafolio (sección `#productos`, card propio en `#proyectos`, mención en README/llm.txt/PDFs). _Regla histórica "permanentemente oculto" derogada por autorización explícita del usuario en la sesión 2026-06-19/20._
10. Si algo está roto: reportar primero, arreglar con autorización

---

## Remisión al CHANGELOG

Ver `CHANGELOG.md` para historial completo de cambios, backups y sesiones.
