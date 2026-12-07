#!/usr/bin/env python3
"""
Generate professional portfolio PDFs for all 6 languages (ES, EN, PT, IT, FR, ZH).
Output: assets/portafolio.pdf, assets/portafolio-english.pdf, etc.
Run: python scripts/generate-portfolio.py
"""

import json
import os
import re
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle,
    KeepTogether,
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

# ── Register CJK font for Chinese ────────────────────
pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))

# ── Paths ────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "assets"))

# ── Colors ───────────────────────────────────────────
NAVY = HexColor("#2c5282")
DARK = HexColor("#1a1a1a")
MUTED = HexColor("#444444")
ACCENT = HexColor("#2563eb")
LINE_COLOR = HexColor("#cccccc")
TABLE_HEADER_BG = HexColor("#2c5282")
TABLE_ALT_BG = HexColor("#f0f4f8")
WHITE = HexColor("#ffffff")

PAGE_W, PAGE_H = letter
MARGIN = 0.7 * inch

# ── Font helpers for CJK ─────────────────────────────
def _font(lang, bold=False):
    if lang == "zh":
        return "STSong-Light"
    return "Helvetica-Bold" if bold else "Helvetica"

# ── Latin runs inside Chinese text ──────────────────
# STSong-Light (CID) no tiene glifo para "ñ": el apellido salia "Acua" y el
# espaciado latino descuadrado. Los tramos no-CJK se dibujan con Helvetica.
_ZH_CURRENT_LANG = {"v": "es"}
_ZH_TAG_SPLIT = re.compile(r"(<[^>]+>)")
_ZH_LATIN_RUN = re.compile(r"[^\u2E80-\u9FFF\u3000-\u303F\uFF00-\uFFEF]+")
_RL_PARAGRAPH = Paragraph


def _wrap_latin_runs(text):
    out = []
    for part in _ZH_TAG_SPLIT.split(str(text)):
        if part.startswith("<") and part.endswith(">"):
            out.append(part)
            continue
        out.append(_ZH_LATIN_RUN.sub(
            lambda m: m.group(0) if not m.group(0).strip()
            else '<font name="Helvetica">%s</font>' % m.group(0), part))
    return "".join(out)


def Paragraph(text, style, *args, **kwargs):  # noqa: N802 - shadows reportlab's
    if _ZH_CURRENT_LANG["v"] == "zh":
        text = _wrap_latin_runs(text)
    return _RL_PARAGRAPH(text, style, *args, **kwargs)

def _font_oblique(lang):
    if lang == "zh":
        return "STSong-Light"
    return "Helvetica-Oblique"


# ═══════════════════════════════════════════════════════
# STYLES
# ═══════════════════════════════════════════════════════

def make_styles(lang="es"):
    fn = _font(lang, False)
    fb = _font(lang, True)
    fo = _font_oblique(lang)

    return dict(
        name=ParagraphStyle(
            "Name", fontName=fb, fontSize=18, leading=22,
            textColor=NAVY, spaceAfter=2,
        ),
        subtitle=ParagraphStyle(
            "Subtitle", fontName=fn, fontSize=10, leading=13,
            textColor=DARK, spaceAfter=6,
        ),
        contact=ParagraphStyle(
            "Contact", fontName=fn, fontSize=8.5, leading=11.5,
            textColor=MUTED, spaceAfter=1.5,
        ),
        heading=ParagraphStyle(
            "Heading", fontName=fb, fontSize=12, leading=15,
            textColor=NAVY, spaceBefore=10, spaceAfter=4,
        ),
        subheading=ParagraphStyle(
            "SubHeading", fontName=fb, fontSize=10, leading=13,
            textColor=DARK, spaceBefore=4, spaceAfter=2,
        ),
        body=ParagraphStyle(
            "Body", fontName=fn, fontSize=9.2, leading=12.5,
            textColor=DARK, spaceAfter=3,
        ),
        bullet=ParagraphStyle(
            "Bullet", fontName=fn, fontSize=9.2, leading=12.5,
            textColor=DARK, spaceAfter=2, leftIndent=12, bulletIndent=0,
            allowWidows=0, allowOrphans=0,
        ),
        link=ParagraphStyle(
            "Link", fontName=fn, fontSize=8.5, leading=11,
            textColor=ACCENT, spaceAfter=1.5, leftIndent=12, bulletIndent=0,
        ),
        table_header=ParagraphStyle(
            "TH", fontName=fb, fontSize=8.5, leading=11,
            textColor=WHITE,
        ),
        table_cell_bold=ParagraphStyle(
            "TCB", fontName=fb, fontSize=8.5, leading=11,
            textColor=DARK,
        ),
        table_cell=ParagraphStyle(
            "TC", fontName=fn, fontSize=8.5, leading=11,
            textColor=DARK,
        ),
        muted=ParagraphStyle(
            "Muted", fontName=fo, fontSize=8.5, leading=11,
            textColor=MUTED, spaceAfter=2,
        ),
    )


def hr():
    return HRFlowable(width="100%", thickness=0.5, color=LINE_COLOR,
                      spaceBefore=2, spaceAfter=6)


def bullet_p(style, text):
    return Paragraph(f"\u2022 {text}", style)


def link_p(style, url, label=None):
    label = label or url
    return Paragraph(f'<link href="{url}">{label}</link>', style)


# ═══════════════════════════════════════════════════════
# CONTACT INFO (shared)
# ═══════════════════════════════════════════════════════

CONTACT = {
    "email": "vladimir.acuna.dev@gmail.com",
    "linkedin": "linkedin.com/in/vladimir-acuna-valdebenito",
    "web": "https://vladimiracunadev-create.github.io/",
    "github": "https://github.com/vladimiracunadev-create",
    "gitlab": "https://gitlab.com/vladimir.acuna.dev-group",
    "country": "Chile",
}

PROJECT_LINKS = {
    "cloud_gh": "https://github.com/vladimiracunadev-create/proyectos-aws",
    "cloud_gl": "https://gitlab.com/vladimir.acuna.dev-group/proyectos-aws-gitlab",
    "micro": "https://github.com/vladimiracunadev-create/devtools-learning-suite",
    "social": "https://github.com/vladimiracunadev-create/social-bot-scheduler",
    "docker": "https://github.com/vladimiracunadev-create/docker-labs",
    "langgraph": "https://github.com/vladimiracunadev-create/langgraph-realworld",
    "mcp": "https://github.com/vladimiracunadev-create/mcp-ollama-local",
}

# La API local es la fuente canónica para proyectos cuyo estado cambia con
# frecuencia. Esto evita que las seis variantes del portafolio conserven
# versiones y métricas antiguas después de ejecutar sync-portfolio.
PROJECT_DESCRIPTION_REPOS = {
    "Modern Cybersecurity Program": "modern-cybersecurity-program",
    "Artificial Intelligence Evolution Program": "artificial-intelligence-evolution-program",
    "Finance and Banking Evolution Program": "finance-and-banking-evolution-program",
    "Blockchain Learning Path": "blockchain-learning-path",
    "Empresa Operativa Chile": "empresa-operativa-chile",
    "Executive Leadership Founder Program": "executive-leadership-founder-program",
    "Machine Operator Program": "machine-operator-program",
    "Neural Network Training Labs": "neural-network-training-labs",
    "Multi Cloud Engineering Program": "multi-cloud-engineering-program",
    "RootCause Web Inspector": "rootcause-web-inspector",
    "Claude Skills Toolkit": "claude-skills-toolkit",
    "Software Engineering Learning Suite": "software-engineering-learning-suite",
    "Chilean School Learning Path": "chilean-school-learning-path",
    "Marketing Sales Growth Evolution Program": "marketing-sales-growth-evolution-program",
    "PDF Reader (Windows · Android)": "pdf-reader-windows-android",
    "Architecture Built Environment Learning Program": "architecture-built-environment-learning-program",
}

_PDF_SYMBOLS_RE = re.compile(
    "[\U0001F1E6-\U0001F1FF\U0001F300-\U0001F9FF\U000020BF\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF\U0000FE00-\U0000FE0F\U0000200D]+"
)


def _refresh_project_descriptions(projects):
    api_path = os.path.join(SCRIPT_DIR, "..", "api", "v1", "projects.json")
    with open(api_path, encoding="utf-8") as stream:
        api_projects = json.load(stream).get("projects", [])
    descriptions = {
        item["url"].rstrip("/").rsplit("/", 1)[-1]: item.get("description", "")
        for item in api_projects if item.get("url") and item.get("description")
    }
    refreshed = []
    for item in projects:
        if item.startswith("<b>Software Engineering Learning Suite"):
            continue
        updated = item
        for label, repo in PROJECT_DESCRIPTION_REPOS.items():
            if item.startswith(f"<b>{label}") and repo in descriptions:
                prefix = item.split("</b>", 1)[0] + "</b>"
                clean = _PDF_SYMBOLS_RE.sub("", descriptions[repo]).replace("≈", "~").strip()
                updated = f"{prefix} {escape(clean)}"
                break
        refreshed.append(updated)
    return refreshed


# ═══════════════════════════════════════════════════════
# TRANSLATIONS
# ═══════════════════════════════════════════════════════

def get_content(lang):
    T = {}

    # ──────────────────── SPANISH ────────────────────
    T["es"] = {
        "subtitle": "Arquitecto de Soluciones | Senior Full-Stack | Modernización, Automatización e IA Aplicada",
        "contact_labels": {
            "email": "Email", "linkedin": "LinkedIn", "web": "Portafolio Web",
            "github": "GitHub", "gitlab": "GitLab", "country": "Pa\u00eds",
        },
        "intro_title": "Introducci\u00f3n Profesional",
        "intro": [
            "Profesional titulado en Ingenier\u00eda en Inform\u00e1tica, con m\u00e1s de 16 a\u00f1os de experiencia desarrollando, manteniendo y modernizando soluciones web para organizaciones p\u00fablicas y privadas. Especializado en sistemas de misi\u00f3n cr\u00edtica, plataformas complejas, continuidad operacional, calidad de datos y rendimiento.",
            "\u00daltimos 14 a\u00f1os especializados en el dise\u00f1o, desarrollo y evoluci\u00f3n de una plataforma educativa/psicom\u00e9trica. Combinando backend, frontend, bases de datos, reportes avanzados, y recientemente automatizaci\u00f3n e IA Ag\u00e9ntica, con foco en resiliencia y observabilidad.",
            "Sello profesional: Modernizaci\u00f3n Progresiva \u2014 tomar sistemas legacy complejos, comprenderlos en profundidad y evolucionarlos hacia un estado moderno, estable y escalable utilizando observabilidad avanzada, resiliencia industrial, arquitectura cloud-native (DevOps/FinOps), asegurando siempre la continuidad operacional.",
        ],
        "vp_title": "Propuesta de Valor",
        "vp": [
            "Modernización de sistemas legacy (PHP 5.x → PHP 8.x, arquitecturas desacopladas)",
            "Diseño/mantención de plataformas web complejas (múltiples módulos, grandes volúmenes de datos, integraciones con banca/pagos/gobierno)",
            "Optimización, Observabilidad, Escalabilidad (SQL tuning, dashboards Prometheus/Grafana)",
            "Automatización, Analytics, IA (reportes PDF/Excel, indicadores, prototipos de IA Agéntica)",
            "Cloud y Gobernanza/FinOps (Terraform, OIDC, AWS Budgets)",
            "Developer Experience/DX (Docker Labs, Hub CLI, doctor/smoke tests)",
            "Perspectiva holística de negocio (estudios en marketing, administración, finanzas)",
        ],
        "projects_title": "Proyectos Actuales y Foco (Portafolio P\u00fablico)",
        "projects_intro": "Repositorios p\u00fablicos demostrando capacidades actuales:",
        "projects": [
            "<b>Arquitectura Resiliente &amp; Infraestructura Inmutable:</b> CI/CD con GitHub Actions/OIDC, Terraform, FinOps/AWS Budgets",
            "<b>Observabilidad &amp; DX:</b> Docker Labs con Prometheus/Grafana, DevTools Learning Suite (Hub CLI), doctor/smoke tests",
            "<b>IA Agéntica:</b> LangGraph v4.15 + Ollama (IA local), 25/25 backends operativos (cobertura 100%), auditoría 8 capas, Docker/caso, CI/CD hardened",
            "<b>Social Bot Scheduler:</b> Matriz de integración 9 ejes, 9 motores de BD, orquestación n8n, Prometheus/Grafana",
            "<b>MCP + Ollama local:</b> Chat IA local, herramientas MCP, 100% privado",
            "<b>Unikernel Labs:</b> Control Center Windows — WSL2 + Node.js + WinForms, servicios Unikraft",
            "<b>ChofyAI Studio:</b> Lanzador IA local macOS — Tauri + Rust + React, Apple Silicon",
            "<b>Problem Driven Systems Lab:</b> Laboratorio Docker-first con 12 problemas reales de ingeniería resueltos en 7 stacks (PHP · Python · Node.js · Java · .NET · Go · Rust): rendimiento, observabilidad, resiliencia, modernización legacy y arquitectura — con evidencia operacional verificable",
            "<b>Claude Skills Toolkit:</b> claude-skills-toolkit · 14 skills agentic para Claude Code · security-audit (12 capas: OSV/KEV/EPSS/SAST/…) · python-lint-guard (paridad local↔CI) · python-deps-pinning · version-bump · md-to-doc · yaml-control · md-lint-fix · docker-cleanup · Zero-deps por defecto · Cross-platform",
            "<b>Gabysql:</b> GabySQL · Base de datos embebida en Rust, multiplataforma, archivo único .db, WAL, API HTTP/JSON y admin web liviano. Diseñada para entornos embebidos y edge",
            "<b>Python Data Science Program:</b> Python Data Science Program v3.11.0 · 232 clases en 9 partes (100%) · App Windows Qt nativa (PySide6) con la clase en HTML + APK Android con las 232 clases embebidas + lab Python (Flask+Jupyter real) · Currículo Python/Polars, ML+Optuna/SHAP, DL (PyTorch/LLMs/LoRA-DPO/MCP/agentes/multimodal/JAX), estadística+causalidad, MLOps, ética, capstones",
            "<b>Automa · PC Orchestrator v0.2.0:</b> Orquestador local de acciones efectivas sobre Windows · 20 flows declarativos JSON que abren ventanas reales, interactúan con DOM, capturan evidencia · Panel local 127.0.0.1 (pywebview + PyInstaller) · Python 3.10+, Playwright (headless/visible), SQLite historial, OCR/visión, uv packaging, 115 pytest tests, instalador Windows firmado · Local-first",
            "<b>RootCause · Windows Inspector v0.11.0:</b> Diagnóstico forense para Windows 10/11 escrito en Rust (edition 2024) · Descubre qué proceso, servicio, carpeta, conexión o traza ETL degrada el equipo · 5 ediciones publicadas: GUI Setup.exe, Portable .zip, CLI single-binary rootcause.exe, módulo PowerShell .psm1, extensión VS Code .vsix · ETW · WPR · SHA256SUMS por release · Diagnóstico primero, intervención después",
            "<b>RootCause Mobile Inspector:</b> RootCause Mobile v0.8.0 — sensor forense de diagnóstico para Android e iOS (Flutter). Compara cada app consigo misma para detectar consumo anómalo, señala stalkerware activo y distingue permisos concedidos de los solo pedidos. Evidencia PDF, 5 idiomas. Sin permiso INTERNET: telemetría cero, verificada en cada build",
            "<b>Modern Gamedev Program:</b> El programa de desarrollo de videojuegos más completo en español — 352 clases en 22 partes, de fundamentos a nivel profesional. 2D/3D, física, shaders, IA, audio, multijugador, VR/AR, optimización y producción; más especialización en ingeniería: sistemas de gameplay, backend, IA generativa y motores. Godot · Unity · Unreal",
            "<b>Modern Cybersecurity Program:</b> El programa de ciberseguridad más completo en español — 340 clases, 19 partes, de fundamentos a nivel experto. Laboratorios Docker, retos CTF, autoevaluaciones, guías PDF/PPTX y mapeo a 7 certificaciones (Security+, PenTest+, CySA+, OSCP, CISSP, BTL1, SANS) con 86–92% de cobertura",
            "<b>Machine Operator Program:</b> Base documental del Programa de Operación y Simulación de Máquinas — mandos, instrumentos, historia, reglamentos y diseño de simulación de motos, autos, buses, grúas, buques, aeronaves y naves espaciales, con foco educativo y de seguridad",
            "<b>Rhino Suite:</b> Rhino Suite · Suite ofimática web y de escritorio construida desde cero — editor de documentos con modelo estructurado, motores Rust/WASM + motor TypeScript compatible, API Go, intercambio DOCX/ODT y monorepo evolutivo por fases",
            "<b>Human Genome Labs:</b> Human Genome Labs v1.0 · Plataforma científica evolutiva y reproducible para genética molecular y genómica · Núcleo TypeScript: secuencias, traducción, ORF, variantes y G-cuádruplex · Contratos ScientificResult · FASTA/GFF3/VCF · Módulos con madurez y evidencia explícitas · CLI + lab web PWA + juego",
            "<b>Wsl Labs:</b> WSL Container Center · Levanta y controla contenedores en Windows con wslc, el motor de contenedores nativo de WSL — 12 casos reales portados de docker-labs, panel de control + launcher. Sin Docker Desktop",
            "<b>Computational Mathematics Program:</b> Matemática computacional en español · 18 partes · 360 clases en 5 etapas: de contar con los dedos a reproducir un paper · 360 demostraciones deterministas verificadas en CI · sin dependencias para aprender · 1080 notebooks · 489 términos de glosario · manual completo en PDF",
            "<b>Modern Business Creation Program:</b> Programa de 24 partes y 336 clases para crear y operar una empresa real en Chile: de la idea a la constitución, el SII, la operación, la crisis y la salida. Con 360 diagramas, glosario de 1.251 términos y manual de 1.541 páginas en PDF",
            "<b>Executive Leadership Founder Program:</b> Programa ejecutivo abierto de 288 clases en 24 partes · 720 h · De asumir tu primer resultado a dirigir una empresa y crear la tuya: liderazgo, equipos, talento, operaciones, KPI/OKR, finanzas, ventas, marketing, producto, estrategia, riesgo, IA, directorio, M&A y founder track Chile · 24 casos, 96 labs y 39 plantillas",
            "<b>Finance and Banking Evolution Program:</b> Programa abierto de 356 clases en 23 partes · 534 h · De calcular un porcentaje a construir y defender un banco digital: matemática financiera, contabilidad NIIF, crédito, riesgos, Basilea III, cumplimiento, finanzas abiertas, pagos transfronterizos, DLT, stablecoins, tokenización y MiCA · 26 casos y fuentes oficiales verificables en cada clase",
            "<b>Blockchain Learning Path:</b> Blockchain Learning Path v0.9.0 · Programa en español: 28 módulos de cero a la infraestructura financiera programable — cripto, Bitcoin, EVM, contratos, seguridad, L2, ZK, DeFi, dinero y liquidación, stablecoins, CBDC/MDBC, pagos y FX, tokenización, RWA, mercados de capitales, custodia y regulación. 70 prácticas, 186 pruebas, apps offline",
            "<b>Universal Code Scanner:</b> Universal Code Scanner v1.1.0 — Lector Flutter de códigos QR y de barras que interpreta antes de actuar: 16 señales de riesgo locales por URL, confirmación explícita, historial e inventario cifrados con AES-256-GCM. Estado de escaneo siempre visible y tono propio de lectura. Android · iOS · macOS · PWA. Telemetría cero",
            "<b>Sandbox Labs:</b> Laboratorio de aislamiento en Linux: ejecuta código, archivos y modelos de negocio ajenos bajo políticas declaradas, y emite evidencia firmada de qué controles se aplicaron de verdad en tu equipo. 36 casos en dos familias — sandboxes técnicos y mercado de capitales con dinero simulado. Experimental y educativo, no un producto de seguridad",
            "<b>Artificial Intelligence Evolution Program:</b> AI Evolution Program v0.2.0 · 180 clases en 15 partes con materia completa · 540 notebooks con ejercicios y soluciones · PDFs por parte + programa completo (~1.100 pags) · La evolución de la IA en español: simbólica, ML, deep learning, LLMs, RAG, agentes, MLOps, seguridad y frontera",
            "<b>RootCause Web Inspector:</b> RootCause Web Inspector v0.1.0 — sensor forense de la superficie del navegador: cookies, sesiones de correo, extensiones, descargas y permisos de sitio. Panel local en 127.0.0.1, extension MV3, CERO dependencias y cero telemetria verificada en CI. Hermano de las ediciones Windows (Rust) y Mobile (Flutter)",
            "<b>Violin Adventure:</b> Mi Aventura con el Violín · App educativa para aprender violín desde los 10 años · 24 lecciones en 6 mundos, afinador cromático, metrónomo y práctica guiada · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.3.0, instaladores firmados en Releases",
            "<b>Multi Cloud Engineering Program:</b> Multi-Cloud Engineering Program v2.0.0 · 288 clases en 24 partes · 1.288 horas · El programa de ingeniería multi-cloud más completo en español: AWS, Azure, GCP, Kubernetes, Terraform, SRE, FinOps y arquitectura de sistemas · Manual PDF de 1.220 páginas, 288 labs deterministas con evidencia JSON, CLI con certificado y portal PWA.",
            "<b>Neural Network Training Labs:</b> Neural Network Training Labs v1.0 · 31 rutas (25 labs + 6 especializaciones) · 93 notebooks · Ciclo completo de ingeniería de IA con datasets públicos reales: sellado de test, registro champion/challenger, API de inferencia, ONNX/INT8/edge, DDP/FSDP2 y cadena de suministro (SBOM/SHA-256). PyTorch · Python 3.11–3.13",
            "<b>Polyglot Programming Labs:</b> El programa de programación comparada en español — 176 clases en 12 partes. Un concepto, 10 lenguajes del núcleo (Python, JS, TS, Java, C#, Go, Rust, C, SQL, PHP) verificados en CI, y un Atlas de ~40 familias. Aprende el concepto una vez y reconócelo en cualquier lenguaje",
                    "<b>Education Pedagogy Learning Sciences Program:</b> Pedagogía, Docencia y Ciencias del Aprendizaje v2.0.0 · 300 clases en 25 partes · El programa de formación pedagógica más completo en español: aprendizaje, didáctica, inclusión, currículum, evaluación, convivencia, IA educativa y liderazgo · Evidencia declarada por clase, 14 rutas por rol, 60 actividades de aula y portal offline 🇨🇱",
            "<b>Marketing Sales Growth Evolution Program:</b> Marketing, Sales & Growth Evolution Program v1.0.0 · 336 clases en 24 partes · El programa de marketing, ventas y crecimiento más completo en español: posicionamiento, pricing, venta consultiva, RevOps, growth, analítica e IA comercial · 1.344 conceptos, 1.008 métricas, 96 obras, 17 rutas por rol y portal offline 🇨🇱",
            "<b>Guitarra Adventure:</b> Mi Aventura con la Guitarra · App educativa para aprender guitarra desde los 10 años · 24 lecciones en 6 mundos, afinador de 6 cuerdas, metrónomo sin deriva y 11 notas grabadas de guitarra real · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.0.0 con instaladores en Releases",
            "<b>Agentic Plugins Toolkit:</b> agentic-plugins-toolkit · 6 plugins agénticos para Claude Code, OpenAI/Codex, Copilot, Gemini y MCP · repository-engineering · legacy-modernization · learning-program-studio · product-evolution · portfolio-governance · rootcause-response · 69 vistas generadas sin drift · Zero-deps",
            "<b>Operational AI Agents:</b> operational-ai-agents · 13 agentes para Claude Code · repository-evolution · legacy-modernization · curriculum-evolution · portfolio-publication · security-remediation · incident-root-cause · professional-profile · Contrato + gates humanos + evidencia verificable · 39 evals deterministas · Zero-deps · Cross-platform",
            "<b>Empresa Operativa Chile:</b> v1.4.0 · Crear, operar y controlar una empresa chilena a través del tiempo: constitución con evidencia, capital y CPT, patente municipal con su base legal, IVA/PPM, F29, cierre anual inmutable y auditoría. Guía, manual y glosario dentro de la app. Android, Windows y navegador. Reglas con fuente oficial. Cero telemetría. 🇨🇱",
            "<b>RootCause macOS Inspector:</b> RootCause macOS Inspector v0.1.0 — sensor forense de ciberseguridad para macOS (Rust): persistencia launchd, Gatekeeper, SIP, FileVault, XProtect, permisos TCC, procesos con firma y vecinos de red. Compara cada superficie con un estado bueno conocido y explica qué cambió, con evidencia. Telemetría: cero. Hermano de Windows, Web y Mobile",
            "<b>Codex Skills Toolkit:</b> codex-skills-toolkit · 19 Agent Skills para Codex · seguridad y supply chain · preflight y flujos funcionales · resiliencia y estado · evidencia de release · Python-first · pnpm · Cross-platform",
            "<b>RootCause QR Inspector:</b> rootcause-qr-inspector · 26 señales locales y 107 pruebas · cámara, imágenes y PDF · evidencia redactada · Flutter/Dart · local-first y telemetría cero · APK Android v0.1.4 publicado",
            "<b>Chilean School Learning Path:</b> 🇨🇱 Matemática y Lenguaje de 1° básico completos: 214 clases en 46 OA · 12.997 propuestas y 2.823 OA · fuentes MINEDUC, evaluación y dificultades de aula · Python + HTML · GitHub Pages",
            "<b>Architecture Built Environment Learning Program:</b> architecture-built-environment-learning-program · 680 clases en 68 partes y 2 fases · 12 rutas · 622 fuentes trazadas · Markdown, lector offline y GitHub Pages · Python · Español",
            "<b>PDF Reader (Windows · Android):</b> PDF Reader v0.3.1 · lector PDF Android-first local y de solo lectura · navegación sin saltos, miniaturas acotadas e historial reabrible · Android 7+, Windows y Web · cero cuentas, permisos sensibles y telemetría · APK firmado",
            "<b>Universal Payments Engineering Lab:</b> Laboratorio autoexplicativo de ingeniería de pagos: 28 familias, DEMO local, estados, ledger, conciliación, seguridad y guías de implementación",
            "<b>Psychometrics and Assessment Program:</b> psychometrics-and-assessment-program · 5 instrumentos · 344 ítems · 81 escalas · scoring auditable · currículo: 40 clases (5 escritas) · licencias trazables · Python 3.11–3.13 · 57 tests",
            "<b>RootCause Server:</b> RootCause Server v0.2.0 — plano de control en Rust que defiende servidores y la red que los rodea: superficie expuesta, ráfagas de autenticación, acceso concedido tras la ráfaga, integridad de archivos críticos y silencio del sensor. 18 reglas con evidencia y runbook — nunca ejecuta nada. Consola local sin dependencias web",
            "<b>AWS Desktop Studio:</b> AWS Desktop Studio · 15 integraciones de inventario + 20 tutoriales · AWS CLI, Electron y localhost · Implementación en desarrollo; no acceso universal · Windows",
            "<b>AI Dataset Foundry:</b> AI Dataset Foundry v0.2.0 — factoría local-first para convertir PDF, Word, web, Git, JSON y CSV en datasets auditables para pretraining, fine-tuning, RAG y evaluación · Windows + Android offline",
            "<b>RootCause Blockchain Security:</b> Laboratorio profesional watch-only de blockchain forensics y root cause analysis para Bitcoin, Ethereum y Polygon: TX, direcciones, reconciliación, grafos, timelines e informes con evidencia verificable. CLI + API local, cero dependencias, nunca claves privadas",
            "<b>RootCause Bitcoin Defense:</b> ₿ RootCause Bitcoin Defense v0.3.0 — defensa watch-only y laboratorio forense UTXO: inputs, outputs, fees, change, procedencia, grafo de transacciones y reconciliación contable en regtest. App local, cero dependencias, nunca pide semillas ni usa fondos reales. Verificado en CI",
            "<b>Decentraland Social Arcade:</b> decentraland-social-arcade · Experiencia 3D social nativa de Decentraland · 1 MVP y arquitectura multijuego · SDK7 + ECS + TypeScript · documentación en español · sin pagos ni telemetría",
            "<b>Commerce Operating System:</b> Commerce OS v0.3.0 · demo conceptual guiada en 6 pestañas: catálogo, stock, CRM, pedidos, pagos mock y trazabilidad · Web, Windows y Android · Sin dinero ni SII real",
            "<b>Pañuelo al Viento · Cueca App:</b> Pañuelo al Viento · Academia interactiva de cueca desde los 10 años · 24 clases, Dojo con huellas y espejo, Pañuelo Lab, Escenario guiado y progreso por habilidades · Flutter local-first · Android + Windows · v0.2.0",
            "<b>QEMU/KVM Labs:</b> qemu-kvm-labs · 12 labs de virtualización real · QEMU, KVM, libvirt, cloud-init y vm-manager · Linux + WSL2",
            "<b>Database Systems Labs:</b> Programa abierto de ingeniería de bases de datos · 74 clases en 15 partes · 230 h · Del modelado conceptual a la arquitectura distribuida, la operación y la recuperación para IA · 120 fuentes con ISBN, DOI o norma citadas clase a clase y verificadas en CI · Glosario de 306 términos · El mismo caso resuelto en 27 motores",
            "<b>Video Transcript Studio:</b> Un video, una lista o un CANAL COMPLETO de YouTube → texto con marcas de tiempo. Whisper 100% local: sin API, sin cuenta, sin telemetría. Asistente de 4 etapas en escritorio Windows + panel local en 127.0.0.1 + CLI, con la misma cola. MD, PDF, TXT, SRT, VTT, JSON, MP3, OGG. FFmpeg incluido. Modo oscuro. 89 tests. 🇪🇸",
            "<b>Framework Ecosystems Labs:</b> Laboratorio de clases comparadas: el mismo contrato ejecutable, sin adaptadores, contra Express, FastAPI, Spring Boot, ASP.NET, Django, Rails, Laravel, React, Vue, Svelte y más. 149 clases en 12 partes (70 construidas, 397 casos verificados en CI) · 210 fuentes con ISBN/DOI · seguridad, datos, interfaz",
            "<b>Software Engineering Learning Suite:</b> software-engineering-learning-suite · 480 clases · 360 borradores públicos con práctica, fuentes y navegación · Python + Pages ·",
            "<b>Lifelong Learning Ecosystem:</b> Brújula curricular federada para aprender durante toda la vida · 30 recorridos reales en 6 áreas · programas, laboratorios y apps conectados con mapas visuales, evidencia verificable y un portal offline accesible",
            "<b>Modern Software Engineering Program:</b> Programa de Ingeniería de Software Moderna · 480 clases, 40 partes y 8 etapas · aprendizaje conectado, práctica, evidencia y fuentes · fundamentos → producto → arquitectura → DevOps → IA · Python + Pages ·",
            "<b>Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program:</b> Programa integral en español · 2.077 clases planificadas · 12 áreas · 133 bloques · 24 rutas profesionales · astronomía, astrofísica, ciencias espaciales e ingeniería aeroespacial · estándar pedagógico, trazabilidad y accesibilidad · licencias diferenciadas",
            "<b>Universal API Orchestrator:</b> Gateway autoalojado en FastAPI para conectar correo, mensajería y colaboración: Gmail, Outlook, WhatsApp, Telegram, Slack, Teams, Discord, Twilio y más. 13 servicios y 69 operaciones, OAuth cifrado, webhooks firmados y escrituras con aprobación e idempotencia: consultar nunca autoriza enviar",
            "<b>Applied Data Analysis and Assessment Lab:</b> Laboratorio de análisis aplicado: 14 cuadernos y 20 problemas DTPM con Pandas, Polars, R, SQL y Excel; gráficos, validación cruzada y límites explícitos",
            "<b>Learning Path Datasets:</b> Datasets multiconocimiento en JSONL con procedencia, licencia y evaluación + base vectorial local (NumPy · Qdrant) · primer pack: 1° básico chileno, 16.386 registros · Python 3.11+",
            "<b>Spherex Releases:</b> AstroTrack · SPHEREx · descargas oficiales v0.4.2 · instaladores Windows, macOS, Linux y Android + PWA para iPhone · 7 releases con sumas SHA-256 · Tauri 2 + Capacitor + GitHub Actions · datos NASA/IPAC IRSA · NASA Space Apps 2026 ·",
            "<b>Professional Recruitment Learning Path:</b> Programa abierto en español sobre selección de personas: 391 clases en 32 bloques y 8 etapas; sin revisión experta independiente",
            "<b>ChromeOS File Explorer:</b> explorador de archivos de escritorio para Chromebook con Linux (Crostini), v0.1.1, Tauri 2 + Rust; validación en equipo físico pendiente",
            "<b>RootCause ChromeOS Inspector:</b> sensor forense local para Chromebook (extensión Manifest V3): presión de CPU, RAM y discos, 31 pruebas; no es un antivirus",
            "<b>RootCause Linux Inspector:</b> diagnóstico de estación Linux en solo lectura que declara lo que no pudo inspeccionar, 37 pruebas; versión alfa v0.1.0",
],
        "project_links_title": "Enlaces de Proyectos",
        "project_link_labels": {
            "cloud_gh": "Cloud/AWS (GitHub)", "cloud_gl": "Cloud/AWS (GitLab)",
            "micro": "DevTools Learning Suite", "social": "Social Bot Scheduler",
            "docker": "Docker Labs", "langgraph": "LangGraph",
            "mcp": "MCP + Ollama",
            "unikernel": "Unikernel Labs",
            "chofyai": "ChofyAI Studio",
 "problem": "Problem Driven Systems Lab",
 "python": "Python Data Science Program",
            "claude": "Claude Skills Toolkit",
            "gabysql": "Gabysql",
            "rootcause": "RootCause Mobile Inspector",
            "modern": "Modern Gamedev Program",
            "machine": "Machine Operator Program",
            "rhino": "Rhino Suite",
            "human": "Human Genome Labs",
            "wsl": "Wsl Labs",
            "computational": "Computational Mathematics Program",
            "executive": "Executive Leadership Founder Program",
            "finance": "Finance and Banking Evolution Program",
            "blockchain": "Blockchain Learning Path",
            "universal": "Universal Code Scanner",
            "sandbox": "Sandbox Labs",
            "artificial": "Artificial Intelligence Evolution Program",
            "violin": "Violin Adventure",
            "multi": "Multi Cloud Engineering Program",
            "neural": "Neural Network Training Labs",
            "polyglot": "Polyglot Programming Labs",
            "education": "Education Pedagogy Learning Sciences Program",
            "marketing": "Marketing Sales Growth Evolution Program",
            "guitarra": "Guitarra Adventure",
            "agentic": "Agentic Plugins Toolkit",
            "operational": "Operational AI Agents",
            "empresa": "Empresa Operativa Chile",
            "codex": "Codex Skills Toolkit",
            "chilean": "Chilean School Learning Path",
            "architecture": "Architecture Built Environment Learning Program",
            "pdf": "PDF Reader (Windows · Android)",
            "psychometrics": "Psychometrics and Assessment Program",
            "aws": "AWS Desktop Studio",
            "ai": "AI Dataset Foundry",
            "decentraland": "Decentraland Social Arcade",
            "commerce": "Commerce Operating System",
            "panuelo": "Pañuelo al Viento · Cueca App",
            "qemu": "QEMU/KVM Labs",
            "database": "Database Systems Labs",
            "video": "Video Transcript Studio",
            "framework": "Framework Ecosystems Labs",
            "software": "Software Engineering Learning Suite",
            "lifelong": "Lifelong Learning Ecosystem",
            "astronomy": "Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program",
            "applied": "Applied Data Analysis and Assessment Lab",
            "learning": "Learning Path Datasets",
            "spherex": "Spherex Releases",
            "professional": "Professional Recruitment Learning Path",
            "chromeos": "ChromeOS File Explorer",
},
        "exp_title": "Experiencia Relevante",
        "exp_main_org": "Plataforma educativa/psicom\u00e9trica (2011\u20132025)",
        "exp_main": [
            "<b>Rol:</b> Desarrollador Senior / Arquitecto de Software (de facto)",
            "<b>Alcance:</b> Fundaci\u00f3n educativa; soluciones para colegios y equipos de orientaci\u00f3n",
            "Dise\u00f1o, desarrollo y mantenci\u00f3n de plataforma web de evaluaci\u00f3n de alumnos",
            "Migraci\u00f3n tecnol\u00f3gica: PHP 5.4 \u2192 PHP 8.2+, migraci\u00f3n JS para rendimiento",
            "M\u00f3dulos de reportes avanzados: PDFs, gr\u00e1ficos, Excel con indicadores psicom\u00e9tricos",
            "Importaci\u00f3n/migraci\u00f3n de datos desde Excel con validaciones",
            "Automatizaci\u00f3n de comunicaciones: mailing masivo (SMTP, Constant Contact), segmentaci\u00f3n",
            "Soporte de alto nivel a usuarios",
            "<b>Seguridad:</b> análisis forense de ataques al servidor, revisión de logs Apache/PHP para detectar actividad anómala de IP desconocidas, pruebas con OWASP ZAP y pruebas de carga con JMeter",
            "<b>Tecnolog\u00edas:</b> PHP 5/8, JavaScript, jQuery, HTML, CSS, SQL Server, MySQL, Apache, Linux, LimeSurvey, JMeter, OWASP ZAP",
        ],
        "exp_prev_title": "Experiencia Previa",
        "exp_prev": [
            "<b>Gobierno (CONACE):</b> Sistemas RRHH, adquisiciones, inventarios, reportes PDF/Excel, m\u00f3dulos de seguridad",
            "<b>Financiero/Pagos (Transbank, PointPay, Corpvida):</b> Sistemas GSET, facturaci\u00f3n, SQL Server/Oracle, VB6 COM, Crystal Reports",
            "<b>Desarrollo web para diversas organizaciones (Giro Ingenier\u00eda, hoteles, colegios):</b> Sitios din\u00e1micos/est\u00e1ticos, intranets, encuestas, ambientes educativos",
        ],
        "edu_title": "Educaci\u00f3n",
        "edu": [
            "Ingenier\u00eda en Inform\u00e1tica, Universidad de Tarapac\u00e1, Arica",
            "T\u00e9cnico en Administraci\u00f3n de Empresas (Marketing), INACAP (Certificaci\u00f3n SAP User)",
            "Cursos varios: J2EE, web m\u00f3vil, ciberseguridad",
        ],
        "tech_title": "Competencias T\u00e9cnicas",
        "tech_header": ["Categor\u00eda", "Tecnolog\u00edas / Herramientas"],
        "tech_rows": [
            ["Backend", "PHP (4/5/8.x), JavaScript/Node.js, TypeScript, Python (FastAPI), Go, Rust, C#, Ruby"],
            ["Frontend", "HTML, CSS, JavaScript"],
            ["Bases de Datos", "SQL Server, MySQL/MariaDB, PostgreSQL, MongoDB, Redis, SQLite, DuckDB"],
            ["Servidores/Entornos", "Docker, Kubernetes, Linux, Windows Server, Apache"],
            ["Cloud/Infraestructura", "Terraform, AWS (S3, Amplify, CloudFront), OIDC, FinOps/Budgets, CI/CD (GitHub Actions/GitLab CI)"],
            ["Observabilidad", "Prometheus, Grafana"],
            ["Calidad/Seguridad", "Hardening, secret scanning (Gitleaks, TruffleHog), anti-inyecci\u00f3n, Trivy, pip-audit"],
            ["Resiliencia", "Circuit breakers, Idempotency"],
            ["IA/Automatizaci\u00f3n", "LangGraph, MCP (Model Context Protocol), Ollama, n8n"],
            ["DX", "Hub CLI, doctor/smoke tests"],
        ],
        "style_title": "Estilo de Trabajo",
        "style": [
            "Orientado a soluciones y al detalle",
            "Responsable y comprometido",
            "Buena comunicaci\u00f3n con equipos no t\u00e9cnicos",
            "Aprendizaje continuo",
        ],
        "obj_title": "Objetivo Actual",
        "obj": "Integrar un equipo donde pueda aportar mi experiencia en modernizaci\u00f3n de sistemas, desarrollo full-stack y operaci\u00f3n de plataformas, contribuyendo a proyectos de alto impacto con foco en calidad, resiliencia y mejora continua.",
        "ref_title": "Referencias Profesionales",
        "ref_name": "Jean Claude Dupry",
        "ref_role": "Ex jefe directo",
        "ref_mobile": "M\u00f3vil: +56 9 9415 6984",
        "footer": "Portafolio Profesional \u2014 P\u00e1g.",
    }

    # ──────────────────── ENGLISH ────────────────────
    T["en"] = {
        "subtitle": "Solutions Architect | Senior Full-Stack | Modernization, Automation & Applied AI",
        "contact_labels": {
            "email": "Email", "linkedin": "LinkedIn", "web": "Web Portfolio",
            "github": "GitHub", "gitlab": "GitLab", "country": "Country",
        },
        "intro_title": "Professional Introduction",
        "intro": [
            "Professional with a degree in Computer Science Engineering, 16+ years of experience developing, maintaining, and modernizing web solutions for public and private organizations. Specialized in mission-critical systems, complex platforms, operational continuity, data quality, and performance.",
            "Last 14 years specialized in the design, development, and evolution of an educational/psychometric platform. Combining backend, frontend, databases, advanced reports, and recently automation and Agentic AI, with a focus on resilience and observability.",
            "Professional hallmark: Progressive Modernization \u2014 taking complex legacy systems, understanding them deeply, and evolving them toward a modern, stable, and scalable state using advanced observability, industrial resilience, cloud-native architecture (DevOps/FinOps), while always ensuring operational continuity.",
        ],
        "vp_title": "Value Proposition",
        "vp": [
            "Legacy system modernization (PHP 5.x → PHP 8.x, decoupled architectures)",
            "Design/maintenance of complex web platforms (multiple modules, large datasets, integrations with banking/payment/government)",
            "Optimization, Observability, Scalability (SQL tuning, Prometheus/Grafana dashboards)",
            "Automation, Analytics, AI (PDF/Excel reports, indicators, Agentic AI prototypes)",
            "Cloud and Governance/FinOps (Terraform, OIDC, AWS Budgets)",
            "Developer Experience/DX (Docker Labs, Hub CLI, doctor/smoke tests)",
            "Holistic business perspective (marketing, administration, finance studies)",
        ],
        "projects_title": "Current Projects and Focus (Public Portfolio)",
        "projects_intro": "Public repositories demonstrating current capabilities:",
        "projects": [
            "<b>Resilient Architecture &amp; Immutable Infrastructure:</b> CI/CD with GitHub Actions/OIDC, Terraform, FinOps/AWS Budgets",
            "<b>Observability &amp; DX:</b> Docker Labs with Prometheus/Grafana, DevTools Learning Suite (Hub CLI), doctor/smoke tests",
            "<b>Agentic AI:</b> LangGraph v4.15 + Ollama (local AI), 25/25 operational backends (100% coverage), 8-layer hardening, Docker per case, hardened CI/CD",
            "<b>Social Bot Scheduler:</b> 9-axis integration matrix, 9 DB engines, n8n orchestration, Prometheus/Grafana",
            "<b>MCP + Ollama local:</b> Local AI chat, MCP tools, 100% private",
            "<b>Unikernel Labs:</b> Windows Control Center — WSL2 + Node.js + WinForms, Unikraft services",
            "<b>ChofyAI Studio:</b> macOS local AI launcher — Tauri + Rust + React, Apple Silicon",
            "<b>Problem Driven Systems Lab:</b> Laboratorio Docker-first con 12 problemas reales de ingeniería resueltos en 7 stacks (PHP · Python · Node.js · Java · .NET · Go · Rust): rendimiento, observabilidad, resiliencia, modernización legacy y arquitectura — con evidencia operacional verificable",
            "<b>Claude Skills Toolkit:</b> claude-skills-toolkit · 14 skills agentic para Claude Code · security-audit (12 capas: OSV/KEV/EPSS/SAST/…) · python-lint-guard (paridad local↔CI) · python-deps-pinning · version-bump · md-to-doc · yaml-control · md-lint-fix · docker-cleanup · Zero-deps por defecto · Cross-platform",
            "<b>Gabysql:</b> GabySQL · Base de datos embebida en Rust, multiplataforma, archivo único .db, WAL, API HTTP/JSON y admin web liviano. Diseñada para entornos embebidos y edge",
            "<b>Python Data Science Program:</b> Python Data Science Program v3.11.0 · 232 clases en 9 partes (100%) · App Windows Qt nativa (PySide6) con la clase en HTML + APK Android con las 232 clases embebidas + lab Python (Flask+Jupyter real) · Currículo Python/Polars, ML+Optuna/SHAP, DL (PyTorch/LLMs/LoRA-DPO/MCP/agentes/multimodal/JAX), estadística+causalidad, MLOps, ética, capstones",
            "<b>Automa · PC Orchestrator v0.2.0:</b> Orquestador local de acciones efectivas sobre Windows · 20 flows declarativos JSON que abren ventanas reales, interactúan con DOM, capturan evidencia · Panel local 127.0.0.1 (pywebview + PyInstaller) · Python 3.10+, Playwright (headless/visible), SQLite historial, OCR/visión, uv packaging, 115 pytest tests, instalador Windows firmado · Local-first",
            "<b>RootCause · Windows Inspector v0.11.0:</b> Diagnóstico forense para Windows 10/11 escrito en Rust (edition 2024) · Descubre qué proceso, servicio, carpeta, conexión o traza ETL degrada el equipo · 5 ediciones publicadas: GUI Setup.exe, Portable .zip, CLI single-binary rootcause.exe, módulo PowerShell .psm1, extensión VS Code .vsix · ETW · WPR · SHA256SUMS por release · Diagnóstico primero, intervención después",
            "<b>RootCause Mobile Inspector:</b> RootCause Mobile v0.8.0 — sensor forense de diagnóstico para Android e iOS (Flutter). Compara cada app consigo misma para detectar consumo anómalo, señala stalkerware activo y distingue permisos concedidos de los solo pedidos. Evidencia PDF, 5 idiomas. Sin permiso INTERNET: telemetría cero, verificada en cada build",
            "<b>Modern Gamedev Program:</b> El programa de desarrollo de videojuegos más completo en español — 352 clases en 22 partes, de fundamentos a nivel profesional. 2D/3D, física, shaders, IA, audio, multijugador, VR/AR, optimización y producción; más especialización en ingeniería: sistemas de gameplay, backend, IA generativa y motores. Godot · Unity · Unreal",
            "<b>Modern Cybersecurity Program:</b> El programa de ciberseguridad más completo en español — 340 clases, 19 partes, de fundamentos a nivel experto. Laboratorios Docker, retos CTF, autoevaluaciones, guías PDF/PPTX y mapeo a 7 certificaciones (Security+, PenTest+, CySA+, OSCP, CISSP, BTL1, SANS) con 86–92% de cobertura",
            "<b>Machine Operator Program:</b> Base documental del Programa de Operación y Simulación de Máquinas — mandos, instrumentos, historia, reglamentos y diseño de simulación de motos, autos, buses, grúas, buques, aeronaves y naves espaciales, con foco educativo y de seguridad",
            "<b>Rhino Suite:</b> Rhino Suite · Suite ofimática web y de escritorio construida desde cero — editor de documentos con modelo estructurado, motores Rust/WASM + motor TypeScript compatible, API Go, intercambio DOCX/ODT y monorepo evolutivo por fases",
            "<b>Human Genome Labs:</b> Human Genome Labs v1.0 · Plataforma científica evolutiva y reproducible para genética molecular y genómica · Núcleo TypeScript: secuencias, traducción, ORF, variantes y G-cuádruplex · Contratos ScientificResult · FASTA/GFF3/VCF · Módulos con madurez y evidencia explícitas · CLI + lab web PWA + juego",
            "<b>Wsl Labs:</b> WSL Container Center · Levanta y controla contenedores en Windows con wslc, el motor de contenedores nativo de WSL — 12 casos reales portados de docker-labs, panel de control + launcher. Sin Docker Desktop",
            "<b>Computational Mathematics Program:</b> Matemática computacional en español · 18 partes · 360 clases en 5 etapas: de contar con los dedos a reproducir un paper · 360 demostraciones deterministas verificadas en CI · sin dependencias para aprender · 1080 notebooks · 489 términos de glosario · manual completo en PDF",
            "<b>Modern Business Creation Program:</b> Programa de 24 partes y 336 clases para crear y operar una empresa real en Chile: de la idea a la constitución, el SII, la operación, la crisis y la salida. Con 360 diagramas, glosario de 1.251 términos y manual de 1.541 páginas en PDF",
            "<b>Executive Leadership Founder Program:</b> Programa ejecutivo abierto de 288 clases en 24 partes · 720 h · De asumir tu primer resultado a dirigir una empresa y crear la tuya: liderazgo, equipos, talento, operaciones, KPI/OKR, finanzas, ventas, marketing, producto, estrategia, riesgo, IA, directorio, M&A y founder track Chile · 24 casos, 96 labs y 39 plantillas",
            "<b>Finance and Banking Evolution Program:</b> Programa abierto de 356 clases en 23 partes · 534 h · De calcular un porcentaje a construir y defender un banco digital: matemática financiera, contabilidad NIIF, crédito, riesgos, Basilea III, cumplimiento, finanzas abiertas, pagos transfronterizos, DLT, stablecoins, tokenización y MiCA · 26 casos y fuentes oficiales verificables en cada clase",
            "<b>Blockchain Learning Path:</b> Blockchain Learning Path v0.9.0 · Programa en español: 28 módulos de cero a la infraestructura financiera programable — cripto, Bitcoin, EVM, contratos, seguridad, L2, ZK, DeFi, dinero y liquidación, stablecoins, CBDC/MDBC, pagos y FX, tokenización, RWA, mercados de capitales, custodia y regulación. 70 prácticas, 186 pruebas, apps offline",
            "<b>Universal Code Scanner:</b> Universal Code Scanner v1.1.0 — Lector Flutter de códigos QR y de barras que interpreta antes de actuar: 16 señales de riesgo locales por URL, confirmación explícita, historial e inventario cifrados con AES-256-GCM. Estado de escaneo siempre visible y tono propio de lectura. Android · iOS · macOS · PWA. Telemetría cero",
            "<b>Sandbox Labs:</b> Laboratorio de aislamiento en Linux: ejecuta código, archivos y modelos de negocio ajenos bajo políticas declaradas, y emite evidencia firmada de qué controles se aplicaron de verdad en tu equipo. 36 casos en dos familias — sandboxes técnicos y mercado de capitales con dinero simulado. Experimental y educativo, no un producto de seguridad",
            "<b>Artificial Intelligence Evolution Program:</b> AI Evolution Program v0.2.0 · 180 clases en 15 partes con materia completa · 540 notebooks con ejercicios y soluciones · PDFs por parte + programa completo (~1.100 pags) · La evolución de la IA en español: simbólica, ML, deep learning, LLMs, RAG, agentes, MLOps, seguridad y frontera",
            "<b>RootCause Web Inspector:</b> RootCause Web Inspector v0.1.0 — sensor forense de la superficie del navegador: cookies, sesiones de correo, extensiones, descargas y permisos de sitio. Panel local en 127.0.0.1, extension MV3, CERO dependencias y cero telemetria verificada en CI. Hermano de las ediciones Windows (Rust) y Mobile (Flutter)",
            "<b>Violin Adventure:</b> Mi Aventura con el Violín · App educativa para aprender violín desde los 10 años · 24 lecciones en 6 mundos, afinador cromático, metrónomo y práctica guiada · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.3.0, instaladores firmados en Releases",
            "<b>Multi Cloud Engineering Program:</b> Multi-Cloud Engineering Program v2.0.0 · 288 clases en 24 partes · 1.288 horas · El programa de ingeniería multi-cloud más completo en español: AWS, Azure, GCP, Kubernetes, Terraform, SRE, FinOps y arquitectura de sistemas · Manual PDF de 1.220 páginas, 288 labs deterministas con evidencia JSON, CLI con certificado y portal PWA.",
            "<b>Neural Network Training Labs:</b> Neural Network Training Labs v1.0 · 31 rutas (25 labs + 6 especializaciones) · 93 notebooks · Ciclo completo de ingeniería de IA con datasets públicos reales: sellado de test, registro champion/challenger, API de inferencia, ONNX/INT8/edge, DDP/FSDP2 y cadena de suministro (SBOM/SHA-256). PyTorch · Python 3.11–3.13",
            "<b>Polyglot Programming Labs:</b> El programa de programación comparada en español — 176 clases en 12 partes. Un concepto, 10 lenguajes del núcleo (Python, JS, TS, Java, C#, Go, Rust, C, SQL, PHP) verificados en CI, y un Atlas de ~40 familias. Aprende el concepto una vez y reconócelo en cualquier lenguaje",
                    "<b>Education Pedagogy Learning Sciences Program:</b> Pedagogía, Docencia y Ciencias del Aprendizaje v2.0.0 · 300 clases en 25 partes · El programa de formación pedagógica más completo en español: aprendizaje, didáctica, inclusión, currículum, evaluación, convivencia, IA educativa y liderazgo · Evidencia declarada por clase, 14 rutas por rol, 60 actividades de aula y portal offline 🇨🇱",
            "<b>Marketing Sales Growth Evolution Program:</b> Marketing, Sales & Growth Evolution Program v1.0.0 · 336 clases en 24 partes · El programa de marketing, ventas y crecimiento más completo en español: posicionamiento, pricing, venta consultiva, RevOps, growth, analítica e IA comercial · 1.344 conceptos, 1.008 métricas, 96 obras, 17 rutas por rol y portal offline 🇨🇱",
            "<b>Guitarra Adventure:</b> Mi Aventura con la Guitarra · App educativa para aprender guitarra desde los 10 años · 24 lecciones en 6 mundos, afinador de 6 cuerdas, metrónomo sin deriva y 11 notas grabadas de guitarra real · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.0.0 con instaladores en Releases",
            "<b>Agentic Plugins Toolkit:</b> agentic-plugins-toolkit · 6 plugins agénticos para Claude Code, OpenAI/Codex, Copilot, Gemini y MCP · repository-engineering · legacy-modernization · learning-program-studio · product-evolution · portfolio-governance · rootcause-response · 69 vistas generadas sin drift · Zero-deps",
            "<b>Operational AI Agents:</b> operational-ai-agents · 13 agentes para Claude Code · repository-evolution · legacy-modernization · curriculum-evolution · portfolio-publication · security-remediation · incident-root-cause · professional-profile · Contrato + gates humanos + evidencia verificable · 39 evals deterministas · Zero-deps · Cross-platform",
            "<b>Empresa Operativa Chile:</b> v1.4.0 · Crear, operar y controlar una empresa chilena a través del tiempo: constitución con evidencia, capital y CPT, patente municipal con su base legal, IVA/PPM, F29, cierre anual inmutable y auditoría. Guía, manual y glosario dentro de la app. Android, Windows y navegador. Reglas con fuente oficial. Cero telemetría. 🇨🇱",
            "<b>RootCause macOS Inspector:</b> RootCause macOS Inspector v0.1.0 — sensor forense de ciberseguridad para macOS (Rust): persistencia launchd, Gatekeeper, SIP, FileVault, XProtect, permisos TCC, procesos con firma y vecinos de red. Compara cada superficie con un estado bueno conocido y explica qué cambió, con evidencia. Telemetría: cero. Hermano de Windows, Web y Mobile",
            "<b>Codex Skills Toolkit:</b> codex-skills-toolkit · 19 Agent Skills para Codex · seguridad y supply chain · preflight y flujos funcionales · resiliencia y estado · evidencia de release · Python-first · pnpm · Cross-platform",
            "<b>RootCause QR Inspector:</b> rootcause-qr-inspector · 26 señales locales y 107 pruebas · cámara, imágenes y PDF · evidencia redactada · Flutter/Dart · local-first y telemetría cero · APK Android v0.1.4 publicado",
            "<b>Chilean School Learning Path:</b> 🇨🇱 Matemática y Lenguaje de 1° básico completos: 214 clases en 46 OA · 12.997 propuestas y 2.823 OA · fuentes MINEDUC, evaluación y dificultades de aula · Python + HTML · GitHub Pages",
            "<b>Architecture Built Environment Learning Program:</b> architecture-built-environment-learning-program · 680 clases en 68 partes y 2 fases · 12 rutas · 622 fuentes trazadas · Markdown, lector offline y GitHub Pages · Python · Español",
            "<b>PDF Reader (Windows · Android):</b> PDF Reader v0.3.1 · lector PDF Android-first local y de solo lectura · navegación sin saltos, miniaturas acotadas e historial reabrible · Android 7+, Windows y Web · cero cuentas, permisos sensibles y telemetría · APK firmado",
            "<b>Universal Payments Engineering Lab:</b> Laboratorio autoexplicativo de ingeniería de pagos: 28 familias, DEMO local, estados, ledger, conciliación, seguridad y guías de implementación",
            "<b>Psychometrics and Assessment Program:</b> psychometrics-and-assessment-program · 5 instrumentos · 344 ítems · 81 escalas · scoring auditable · currículo: 40 clases (5 escritas) · licencias trazables · Python 3.11–3.13 · 57 tests",
            "<b>RootCause Server:</b> RootCause Server v0.2.0 — plano de control en Rust que defiende servidores y la red que los rodea: superficie expuesta, ráfagas de autenticación, acceso concedido tras la ráfaga, integridad de archivos críticos y silencio del sensor. 18 reglas con evidencia y runbook — nunca ejecuta nada. Consola local sin dependencias web",
            "<b>AWS Desktop Studio:</b> AWS Desktop Studio · 15 integraciones de inventario + 20 tutoriales · AWS CLI, Electron y localhost · Implementación en desarrollo; no acceso universal · Windows",
            "<b>AI Dataset Foundry:</b> AI Dataset Foundry v0.2.0 — factoría local-first para convertir PDF, Word, web, Git, JSON y CSV en datasets auditables para pretraining, fine-tuning, RAG y evaluación · Windows + Android offline",
            "<b>RootCause Blockchain Security:</b> Laboratorio profesional watch-only de blockchain forensics y root cause analysis para Bitcoin, Ethereum y Polygon: TX, direcciones, reconciliación, grafos, timelines e informes con evidencia verificable. CLI + API local, cero dependencias, nunca claves privadas",
            "<b>RootCause Bitcoin Defense:</b> ₿ RootCause Bitcoin Defense v0.3.0 — defensa watch-only y laboratorio forense UTXO: inputs, outputs, fees, change, procedencia, grafo de transacciones y reconciliación contable en regtest. App local, cero dependencias, nunca pide semillas ni usa fondos reales. Verificado en CI",
            "<b>Decentraland Social Arcade:</b> decentraland-social-arcade · Experiencia 3D social nativa de Decentraland · 1 MVP y arquitectura multijuego · SDK7 + ECS + TypeScript · documentación en español · sin pagos ni telemetría",
            "<b>Commerce Operating System:</b> Commerce OS v0.3.0 · demo conceptual guiada en 6 pestañas: catálogo, stock, CRM, pedidos, pagos mock y trazabilidad · Web, Windows y Android · Sin dinero ni SII real",
            "<b>Pañuelo al Viento · Cueca App:</b> Pañuelo al Viento · Academia interactiva de cueca desde los 10 años · 24 clases, Dojo con huellas y espejo, Pañuelo Lab, Escenario guiado y progreso por habilidades · Flutter local-first · Android + Windows · v0.2.0",
            "<b>QEMU/KVM Labs:</b> qemu-kvm-labs · 12 labs de virtualización real · QEMU, KVM, libvirt, cloud-init y vm-manager · Linux + WSL2",
            "<b>Database Systems Labs:</b> Programa abierto de ingeniería de bases de datos · 74 clases en 15 partes · 230 h · Del modelado conceptual a la arquitectura distribuida, la operación y la recuperación para IA · 120 fuentes con ISBN, DOI o norma citadas clase a clase y verificadas en CI · Glosario de 306 términos · El mismo caso resuelto en 27 motores",
            "<b>Video Transcript Studio:</b> Un video, una lista o un CANAL COMPLETO de YouTube → texto con marcas de tiempo. Whisper 100% local: sin API, sin cuenta, sin telemetría. Asistente de 4 etapas en escritorio Windows + panel local en 127.0.0.1 + CLI, con la misma cola. MD, PDF, TXT, SRT, VTT, JSON, MP3, OGG. FFmpeg incluido. Modo oscuro. 89 tests. 🇪🇸",
            "<b>Framework Ecosystems Labs:</b> Laboratorio de clases comparadas: el mismo contrato ejecutable, sin adaptadores, contra Express, FastAPI, Spring Boot, ASP.NET, Django, Rails, Laravel, React, Vue, Svelte y más. 149 clases en 12 partes (70 construidas, 397 casos verificados en CI) · 210 fuentes con ISBN/DOI · seguridad, datos, interfaz",
            "<b>Software Engineering Learning Suite:</b> software-engineering-learning-suite · 480 clases · 360 borradores públicos con práctica, fuentes y navegación · Python + Pages ·",
            "<b>Lifelong Learning Ecosystem:</b> Brújula curricular federada para aprender durante toda la vida · 30 recorridos reales en 6 áreas · programas, laboratorios y apps conectados con mapas visuales, evidencia verificable y un portal offline accesible",
            "<b>Modern Software Engineering Program:</b> Programa de Ingeniería de Software Moderna · 480 clases, 40 partes y 8 etapas · aprendizaje conectado, práctica, evidencia y fuentes · fundamentos → producto → arquitectura → DevOps → IA · Python + Pages ·",
            "<b>Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program:</b> Programa integral en español · 2.077 clases planificadas · 12 áreas · 133 bloques · 24 rutas profesionales · astronomía, astrofísica, ciencias espaciales e ingeniería aeroespacial · estándar pedagógico, trazabilidad y accesibilidad · licencias diferenciadas",
            "<b>Universal API Orchestrator:</b> Gateway autoalojado en FastAPI para conectar correo, mensajería y colaboración: Gmail, Outlook, WhatsApp, Telegram, Slack, Teams, Discord, Twilio y más. 13 servicios y 69 operaciones, OAuth cifrado, webhooks firmados y escrituras con aprobación e idempotencia: consultar nunca autoriza enviar",
            "<b>Applied Data Analysis and Assessment Lab:</b> Laboratorio de análisis aplicado: 14 cuadernos y 20 problemas DTPM con Pandas, Polars, R, SQL y Excel; gráficos, validación cruzada y límites explícitos",
            "<b>Learning Path Datasets:</b> Datasets multiconocimiento en JSONL con procedencia, licencia y evaluación + base vectorial local (NumPy · Qdrant) · primer pack: 1° básico chileno, 16.386 registros · Python 3.11+",
            "<b>Spherex Releases:</b> AstroTrack · SPHEREx · descargas oficiales v0.4.2 · instaladores Windows, macOS, Linux y Android + PWA para iPhone · 7 releases con sumas SHA-256 · Tauri 2 + Capacitor + GitHub Actions · datos NASA/IPAC IRSA · NASA Space Apps 2026 ·",
            "<b>Professional Recruitment Learning Path:</b> Open Spanish-language program on personnel selection: 391 lessons in 32 blocks and 8 stages; no independent expert review yet",
            "<b>ChromeOS File Explorer:</b> desktop file explorer for Chromebooks with Linux (Crostini), v0.1.1, Tauri 2 + Rust; physical-device validation pending",
            "<b>RootCause ChromeOS Inspector:</b> local forensic sensor for Chromebook (Manifest V3 extension): CPU, RAM and disk pressure, 31 tests; not an antivirus",
            "<b>RootCause Linux Inspector:</b> read-only Linux workstation diagnostics that states what it could not inspect, 37 tests; alpha v0.1.0",
],
        "project_links_title": "Project Links",
        "project_link_labels": {
            "cloud_gh": "Cloud/AWS (GitHub)", "cloud_gl": "Cloud/AWS (GitLab)",
            "micro": "DevTools Learning Suite", "social": "Social Bot Scheduler",
            "docker": "Docker Labs", "langgraph": "LangGraph",
            "mcp": "MCP + Ollama",
            "unikernel": "Unikernel Labs",
            "chofyai": "ChofyAI Studio",
 "problem": "Problem Driven Systems Lab",
 "python": "Python Data Science Program",
            "claude": "Claude Skills Toolkit",
            "gabysql": "Gabysql",
            "rootcause": "RootCause Mobile Inspector",
            "modern": "Modern Gamedev Program",
            "machine": "Machine Operator Program",
            "rhino": "Rhino Suite",
            "human": "Human Genome Labs",
            "wsl": "Wsl Labs",
            "computational": "Computational Mathematics Program",
            "executive": "Executive Leadership Founder Program",
            "finance": "Finance and Banking Evolution Program",
            "blockchain": "Blockchain Learning Path",
            "universal": "Universal Code Scanner",
            "sandbox": "Sandbox Labs",
            "artificial": "Artificial Intelligence Evolution Program",
            "violin": "Violin Adventure",
            "multi": "Multi Cloud Engineering Program",
            "neural": "Neural Network Training Labs",
            "polyglot": "Polyglot Programming Labs",
            "education": "Education Pedagogy Learning Sciences Program",
            "marketing": "Marketing Sales Growth Evolution Program",
            "guitarra": "Guitarra Adventure",
            "agentic": "Agentic Plugins Toolkit",
            "operational": "Operational AI Agents",
            "empresa": "Empresa Operativa Chile",
            "codex": "Codex Skills Toolkit",
            "chilean": "Chilean School Learning Path",
            "architecture": "Architecture Built Environment Learning Program",
            "pdf": "PDF Reader (Windows · Android)",
            "psychometrics": "Psychometrics and Assessment Program",
            "aws": "AWS Desktop Studio",
            "ai": "AI Dataset Foundry",
            "decentraland": "Decentraland Social Arcade",
            "commerce": "Commerce Operating System",
            "panuelo": "Pañuelo al Viento · Cueca App",
            "qemu": "QEMU/KVM Labs",
            "database": "Database Systems Labs",
            "video": "Video Transcript Studio",
            "framework": "Framework Ecosystems Labs",
            "software": "Software Engineering Learning Suite",
            "lifelong": "Lifelong Learning Ecosystem",
            "astronomy": "Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program",
            "applied": "Applied Data Analysis and Assessment Lab",
            "learning": "Learning Path Datasets",
            "spherex": "Spherex Releases",
            "professional": "Professional Recruitment Learning Path",
            "chromeos": "ChromeOS File Explorer",
},
        "exp_title": "Relevant Experience",
        "exp_main_org": "Educational/psychometric platform (2011\u20132025)",
        "exp_main": [
            "<b>Role:</b> Senior Developer / Software Architect (de facto)",
            "<b>Scope:</b> Educational foundation; solutions for schools and guidance teams",
            "Design, development, and maintenance of student assessment web platform",
            "Tech migration: PHP 5.4 \u2192 PHP 8.2+, JS migration for performance",
            "Advanced reporting modules: PDFs, charts, Excel with psychometric indicators",
            "Data import/migration from Excel with validation",
            "Communication automation: mass email (SMTP, Constant Contact), segmentation",
            "High-level user support",
            "<b>Security:</b> forensic analysis of server attacks, Apache/PHP log review to detect anomalous activity from unknown IPs, OWASP ZAP testing and JMeter load testing",
            "<b>Technologies:</b> PHP 5/8, JavaScript, jQuery, HTML, CSS, SQL Server, MySQL, Apache, Linux, LimeSurvey, JMeter, OWASP ZAP",
        ],
        "exp_prev_title": "Previous Experience",
        "exp_prev": [
            "<b>Government (CONACE):</b> HR systems, procurement, inventories, PDF/Excel reports, security modules",
            "<b>Financial/Payment (Transbank, PointPay, Corpvida):</b> GSET systems, billing, SQL Server/Oracle, VB6 COM, Crystal Reports",
            "<b>Web development for diverse organizations (Giro Ingenier\u00eda, hotels, schools):</b> Dynamic/static sites, intranets, surveys, educational environments",
        ],
        "edu_title": "Education",
        "edu": [
            "Computer Science Engineering, Universidad de Tarapac\u00e1, Arica",
            "Business Administration Technician (Marketing), INACAP (SAP User certification)",
            "Various courses: J2EE, mobile web, cybersecurity",
        ],
        "tech_title": "Technical Competencies",
        "tech_header": ["Category", "Technologies / Tools"],
        "tech_rows": [
            ["Backend", "PHP (4/5/8.x), JavaScript/Node.js, TypeScript, Python (FastAPI), Go, Rust, C#, Ruby"],
            ["Frontend", "HTML, CSS, JavaScript"],
            ["Databases", "SQL Server, MySQL/MariaDB, PostgreSQL, MongoDB, Redis, SQLite, DuckDB"],
            ["Servers/Environments", "Docker, Kubernetes, Linux, Windows Server, Apache"],
            ["Cloud/Infrastructure", "Terraform, AWS (S3, Amplify, CloudFront), OIDC, FinOps/Budgets, CI/CD (GitHub Actions/GitLab CI)"],
            ["Observability", "Prometheus, Grafana"],
            ["Quality/Security", "Hardening, secret scanning (Gitleaks, TruffleHog), anti-injection, Trivy, pip-audit"],
            ["Resilience", "Circuit breakers, Idempotency"],
            ["AI/Automation", "LangGraph, MCP (Model Context Protocol), Ollama, n8n"],
            ["DX", "Hub CLI, doctor/smoke tests"],
        ],
        "style_title": "Work Style",
        "style": [
            "Solution and detail-oriented",
            "Responsible and committed",
            "Good communication with non-technical teams",
            "Continuous learning",
        ],
        "obj_title": "Current Objective",
        "obj": "Join a team where I can contribute my experience in system modernization, full-stack development, and platform operations, contributing to high-impact projects with a focus on quality, resilience, and continuous improvement.",
        "ref_title": "Professional References",
        "ref_name": "Jean Claude Dupry",
        "ref_role": "Former direct manager",
        "ref_mobile": "Mobile: +56 9 9415 6984",
        "footer": "Professional Portfolio \u2014 Page",
    }

    # ──────────────────── PORTUGUESE ─────────────────
    T["pt"] = {
        "subtitle": "Arquiteto de Soluções | Senior Full-Stack | Modernização, Automação e IA Aplicada",
        "contact_labels": {
            "email": "Email", "linkedin": "LinkedIn", "web": "Portf\u00f3lio Web",
            "github": "GitHub", "gitlab": "GitLab", "country": "Pa\u00eds",
        },
        "intro_title": "Introdu\u00e7\u00e3o Profissional",
        "intro": [
            "Profissional formado em Engenharia da Computa\u00e7\u00e3o, com mais de 16 anos de experi\u00eancia desenvolvendo, mantendo e modernizando solu\u00e7\u00f5es web para organiza\u00e7\u00f5es p\u00fablicas e privadas. Especializado em sistemas de miss\u00e3o cr\u00edtica, plataformas complexas, continuidade operacional, qualidade de dados e desempenho.",
            "\u00daltimos 14 anos especializados no design, desenvolvimento e evolu\u00e7\u00e3o de uma plataforma educacional/psicom\u00e9trica. Combinando backend, frontend, bancos de dados, relat\u00f3rios avan\u00e7ados, e recentemente automa\u00e7\u00e3o e IA Ag\u00eantica, com foco em resili\u00eancia e observabilidade.",
            "Marca profissional: Moderniza\u00e7\u00e3o Progressiva \u2014 pegar sistemas legados complexos, compreend\u00ea-los profundamente e evolu\u00ed-los para um estado moderno, est\u00e1vel e escal\u00e1vel usando observabilidade avan\u00e7ada, resili\u00eancia industrial, arquitetura cloud-native (DevOps/FinOps), sempre garantindo a continuidade operacional.",
        ],
        "vp_title": "Proposta de Valor",
        "vp": [
            "Modernização de sistemas legados (PHP 5.x → PHP 8.x, arquiteturas desacopladas)",
            "Design/manutenção de plataformas web complexas (múltiplos módulos, grandes volumes de dados, integrações com bancos/pagamentos/governo)",
            "Otimização, Observabilidade, Escalabilidade (SQL tuning, dashboards Prometheus/Grafana)",
            "Automação, Analytics, IA (relatórios PDF/Excel, indicadores, protótipos de IA Agêntica)",
            "Cloud e Governança/FinOps (Terraform, OIDC, AWS Budgets)",
            "Developer Experience/DX (Docker Labs, Hub CLI, doctor/smoke tests)",
            "Perspectiva holística de negócios (estudos em marketing, administração, finanças)",
        ],
        "projects_title": "Projetos Atuais e Foco (Portf\u00f3lio P\u00fablico)",
        "projects_intro": "Reposit\u00f3rios p\u00fablicos demonstrando capacidades atuais:",
        "projects": [
            "<b>Arquitetura Resiliente &amp; Infraestrutura Imutável:</b> CI/CD com GitHub Actions/OIDC, Terraform, FinOps/AWS Budgets",
            "<b>Observabilidade &amp; DX:</b> Docker Labs com Prometheus/Grafana, DevTools Learning Suite (Hub CLI), doctor/smoke tests",
            "<b>IA Agêntica:</b> LangGraph v4.15 + Ollama (IA local), 25/25 backends operativos (cobertura 100%), auditoría 8 capas, Docker/caso, CI/CD hardened",
            "<b>Social Bot Scheduler:</b> Matriz de integração 9 eixos, 9 motores de BD, orquestração n8n, Prometheus/Grafana",
            "<b>MCP + Ollama local:</b> Chat IA local, ferramentas MCP, 100% privado",
            "<b>Unikernel Labs:</b> Control Center Windows — WSL2 + Node.js + WinForms, serviços Unikraft",
            "<b>ChofyAI Studio:</b> Launcher IA local macOS — Tauri + Rust + React, Apple Silicon",
            "<b>Problem Driven Systems Lab:</b> Laboratorio Docker-first con 12 problemas reales de ingeniería resueltos en 7 stacks (PHP · Python · Node.js · Java · .NET · Go · Rust): rendimiento, observabilidad, resiliencia, modernización legacy y arquitectura — con evidencia operacional verificable",
            "<b>Claude Skills Toolkit:</b> claude-skills-toolkit · 14 skills agentic para Claude Code · security-audit (12 capas: OSV/KEV/EPSS/SAST/…) · python-lint-guard (paridad local↔CI) · python-deps-pinning · version-bump · md-to-doc · yaml-control · md-lint-fix · docker-cleanup · Zero-deps por defecto · Cross-platform",
            "<b>Gabysql:</b> GabySQL · Base de datos embebida en Rust, multiplataforma, archivo único .db, WAL, API HTTP/JSON y admin web liviano. Diseñada para entornos embebidos y edge",
            "<b>Python Data Science Program:</b> Python Data Science Program v3.11.0 · 232 clases en 9 partes (100%) · App Windows Qt nativa (PySide6) con la clase en HTML + APK Android con las 232 clases embebidas + lab Python (Flask+Jupyter real) · Currículo Python/Polars, ML+Optuna/SHAP, DL (PyTorch/LLMs/LoRA-DPO/MCP/agentes/multimodal/JAX), estadística+causalidad, MLOps, ética, capstones",
            "<b>Automa · PC Orchestrator v0.2.0:</b> Orquestador local de acciones efectivas sobre Windows · 20 flows declarativos JSON que abren ventanas reales, interactúan con DOM, capturan evidencia · Panel local 127.0.0.1 (pywebview + PyInstaller) · Python 3.10+, Playwright (headless/visible), SQLite historial, OCR/visión, uv packaging, 115 pytest tests, instalador Windows firmado · Local-first",
            "<b>RootCause · Windows Inspector v0.11.0:</b> Diagnóstico forense para Windows 10/11 escrito en Rust (edition 2024) · Descubre qué proceso, servicio, carpeta, conexión o traza ETL degrada el equipo · 5 ediciones publicadas: GUI Setup.exe, Portable .zip, CLI single-binary rootcause.exe, módulo PowerShell .psm1, extensión VS Code .vsix · ETW · WPR · SHA256SUMS por release · Diagnóstico primero, intervención después",
            "<b>RootCause Mobile Inspector:</b> RootCause Mobile v0.8.0 — sensor forense de diagnóstico para Android e iOS (Flutter). Compara cada app consigo misma para detectar consumo anómalo, señala stalkerware activo y distingue permisos concedidos de los solo pedidos. Evidencia PDF, 5 idiomas. Sin permiso INTERNET: telemetría cero, verificada en cada build",
            "<b>Modern Gamedev Program:</b> El programa de desarrollo de videojuegos más completo en español — 352 clases en 22 partes, de fundamentos a nivel profesional. 2D/3D, física, shaders, IA, audio, multijugador, VR/AR, optimización y producción; más especialización en ingeniería: sistemas de gameplay, backend, IA generativa y motores. Godot · Unity · Unreal",
            "<b>Modern Cybersecurity Program:</b> El programa de ciberseguridad más completo en español — 340 clases, 19 partes, de fundamentos a nivel experto. Laboratorios Docker, retos CTF, autoevaluaciones, guías PDF/PPTX y mapeo a 7 certificaciones (Security+, PenTest+, CySA+, OSCP, CISSP, BTL1, SANS) con 86–92% de cobertura",
            "<b>Machine Operator Program:</b> Base documental del Programa de Operación y Simulación de Máquinas — mandos, instrumentos, historia, reglamentos y diseño de simulación de motos, autos, buses, grúas, buques, aeronaves y naves espaciales, con foco educativo y de seguridad",
            "<b>Rhino Suite:</b> Rhino Suite · Suite ofimática web y de escritorio construida desde cero — editor de documentos con modelo estructurado, motores Rust/WASM + motor TypeScript compatible, API Go, intercambio DOCX/ODT y monorepo evolutivo por fases",
            "<b>Human Genome Labs:</b> Human Genome Labs v1.0 · Plataforma científica evolutiva y reproducible para genética molecular y genómica · Núcleo TypeScript: secuencias, traducción, ORF, variantes y G-cuádruplex · Contratos ScientificResult · FASTA/GFF3/VCF · Módulos con madurez y evidencia explícitas · CLI + lab web PWA + juego",
            "<b>Wsl Labs:</b> WSL Container Center · Levanta y controla contenedores en Windows con wslc, el motor de contenedores nativo de WSL — 12 casos reales portados de docker-labs, panel de control + launcher. Sin Docker Desktop",
            "<b>Computational Mathematics Program:</b> Matemática computacional en español · 18 partes · 360 clases en 5 etapas: de contar con los dedos a reproducir un paper · 360 demostraciones deterministas verificadas en CI · sin dependencias para aprender · 1080 notebooks · 489 términos de glosario · manual completo en PDF",
            "<b>Modern Business Creation Program:</b> Programa de 24 partes y 336 clases para crear y operar una empresa real en Chile: de la idea a la constitución, el SII, la operación, la crisis y la salida. Con 360 diagramas, glosario de 1.251 términos y manual de 1.541 páginas en PDF",
            "<b>Executive Leadership Founder Program:</b> Programa ejecutivo abierto de 288 clases en 24 partes · 720 h · De asumir tu primer resultado a dirigir una empresa y crear la tuya: liderazgo, equipos, talento, operaciones, KPI/OKR, finanzas, ventas, marketing, producto, estrategia, riesgo, IA, directorio, M&A y founder track Chile · 24 casos, 96 labs y 39 plantillas",
            "<b>Finance and Banking Evolution Program:</b> Programa abierto de 356 clases en 23 partes · 534 h · De calcular un porcentaje a construir y defender un banco digital: matemática financiera, contabilidad NIIF, crédito, riesgos, Basilea III, cumplimiento, finanzas abiertas, pagos transfronterizos, DLT, stablecoins, tokenización y MiCA · 26 casos y fuentes oficiales verificables en cada clase",
            "<b>Blockchain Learning Path:</b> Blockchain Learning Path v0.9.0 · Programa en español: 28 módulos de cero a la infraestructura financiera programable — cripto, Bitcoin, EVM, contratos, seguridad, L2, ZK, DeFi, dinero y liquidación, stablecoins, CBDC/MDBC, pagos y FX, tokenización, RWA, mercados de capitales, custodia y regulación. 70 prácticas, 186 pruebas, apps offline",
            "<b>Universal Code Scanner:</b> Universal Code Scanner v1.1.0 — Lector Flutter de códigos QR y de barras que interpreta antes de actuar: 16 señales de riesgo locales por URL, confirmación explícita, historial e inventario cifrados con AES-256-GCM. Estado de escaneo siempre visible y tono propio de lectura. Android · iOS · macOS · PWA. Telemetría cero",
            "<b>Sandbox Labs:</b> Laboratorio de aislamiento en Linux: ejecuta código, archivos y modelos de negocio ajenos bajo políticas declaradas, y emite evidencia firmada de qué controles se aplicaron de verdad en tu equipo. 36 casos en dos familias — sandboxes técnicos y mercado de capitales con dinero simulado. Experimental y educativo, no un producto de seguridad",
            "<b>Artificial Intelligence Evolution Program:</b> AI Evolution Program v0.2.0 · 180 clases en 15 partes con materia completa · 540 notebooks con ejercicios y soluciones · PDFs por parte + programa completo (~1.100 pags) · La evolución de la IA en español: simbólica, ML, deep learning, LLMs, RAG, agentes, MLOps, seguridad y frontera",
            "<b>RootCause Web Inspector:</b> RootCause Web Inspector v0.1.0 — sensor forense de la superficie del navegador: cookies, sesiones de correo, extensiones, descargas y permisos de sitio. Panel local en 127.0.0.1, extension MV3, CERO dependencias y cero telemetria verificada en CI. Hermano de las ediciones Windows (Rust) y Mobile (Flutter)",
            "<b>Violin Adventure:</b> Mi Aventura con el Violín · App educativa para aprender violín desde los 10 años · 24 lecciones en 6 mundos, afinador cromático, metrónomo y práctica guiada · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.3.0, instaladores firmados en Releases",
            "<b>Multi Cloud Engineering Program:</b> Multi-Cloud Engineering Program v2.0.0 · 288 clases en 24 partes · 1.288 horas · El programa de ingeniería multi-cloud más completo en español: AWS, Azure, GCP, Kubernetes, Terraform, SRE, FinOps y arquitectura de sistemas · Manual PDF de 1.220 páginas, 288 labs deterministas con evidencia JSON, CLI con certificado y portal PWA.",
            "<b>Neural Network Training Labs:</b> Neural Network Training Labs v1.0 · 31 rutas (25 labs + 6 especializaciones) · 93 notebooks · Ciclo completo de ingeniería de IA con datasets públicos reales: sellado de test, registro champion/challenger, API de inferencia, ONNX/INT8/edge, DDP/FSDP2 y cadena de suministro (SBOM/SHA-256). PyTorch · Python 3.11–3.13",
            "<b>Polyglot Programming Labs:</b> El programa de programación comparada en español — 176 clases en 12 partes. Un concepto, 10 lenguajes del núcleo (Python, JS, TS, Java, C#, Go, Rust, C, SQL, PHP) verificados en CI, y un Atlas de ~40 familias. Aprende el concepto una vez y reconócelo en cualquier lenguaje",
                    "<b>Education Pedagogy Learning Sciences Program:</b> Pedagogía, Docencia y Ciencias del Aprendizaje v2.0.0 · 300 clases en 25 partes · El programa de formación pedagógica más completo en español: aprendizaje, didáctica, inclusión, currículum, evaluación, convivencia, IA educativa y liderazgo · Evidencia declarada por clase, 14 rutas por rol, 60 actividades de aula y portal offline 🇨🇱",
            "<b>Marketing Sales Growth Evolution Program:</b> Marketing, Sales & Growth Evolution Program v1.0.0 · 336 clases en 24 partes · El programa de marketing, ventas y crecimiento más completo en español: posicionamiento, pricing, venta consultiva, RevOps, growth, analítica e IA comercial · 1.344 conceptos, 1.008 métricas, 96 obras, 17 rutas por rol y portal offline 🇨🇱",
            "<b>Guitarra Adventure:</b> Mi Aventura con la Guitarra · App educativa para aprender guitarra desde los 10 años · 24 lecciones en 6 mundos, afinador de 6 cuerdas, metrónomo sin deriva y 11 notas grabadas de guitarra real · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.0.0 con instaladores en Releases",
            "<b>Agentic Plugins Toolkit:</b> agentic-plugins-toolkit · 6 plugins agénticos para Claude Code, OpenAI/Codex, Copilot, Gemini y MCP · repository-engineering · legacy-modernization · learning-program-studio · product-evolution · portfolio-governance · rootcause-response · 69 vistas generadas sin drift · Zero-deps",
            "<b>Operational AI Agents:</b> operational-ai-agents · 13 agentes para Claude Code · repository-evolution · legacy-modernization · curriculum-evolution · portfolio-publication · security-remediation · incident-root-cause · professional-profile · Contrato + gates humanos + evidencia verificable · 39 evals deterministas · Zero-deps · Cross-platform",
            "<b>Empresa Operativa Chile:</b> v1.4.0 · Crear, operar y controlar una empresa chilena a través del tiempo: constitución con evidencia, capital y CPT, patente municipal con su base legal, IVA/PPM, F29, cierre anual inmutable y auditoría. Guía, manual y glosario dentro de la app. Android, Windows y navegador. Reglas con fuente oficial. Cero telemetría. 🇨🇱",
            "<b>RootCause macOS Inspector:</b> RootCause macOS Inspector v0.1.0 — sensor forense de ciberseguridad para macOS (Rust): persistencia launchd, Gatekeeper, SIP, FileVault, XProtect, permisos TCC, procesos con firma y vecinos de red. Compara cada superficie con un estado bueno conocido y explica qué cambió, con evidencia. Telemetría: cero. Hermano de Windows, Web y Mobile",
            "<b>Codex Skills Toolkit:</b> codex-skills-toolkit · 19 Agent Skills para Codex · seguridad y supply chain · preflight y flujos funcionales · resiliencia y estado · evidencia de release · Python-first · pnpm · Cross-platform",
            "<b>RootCause QR Inspector:</b> rootcause-qr-inspector · 26 señales locales y 107 pruebas · cámara, imágenes y PDF · evidencia redactada · Flutter/Dart · local-first y telemetría cero · APK Android v0.1.4 publicado",
            "<b>Chilean School Learning Path:</b> 🇨🇱 Matemática y Lenguaje de 1° básico completos: 214 clases en 46 OA · 12.997 propuestas y 2.823 OA · fuentes MINEDUC, evaluación y dificultades de aula · Python + HTML · GitHub Pages",
            "<b>Architecture Built Environment Learning Program:</b> architecture-built-environment-learning-program · 680 clases en 68 partes y 2 fases · 12 rutas · 622 fuentes trazadas · Markdown, lector offline y GitHub Pages · Python · Español",
            "<b>PDF Reader (Windows · Android):</b> PDF Reader v0.3.1 · lector PDF Android-first local y de solo lectura · navegación sin saltos, miniaturas acotadas e historial reabrible · Android 7+, Windows y Web · cero cuentas, permisos sensibles y telemetría · APK firmado",
            "<b>Universal Payments Engineering Lab:</b> Laboratorio autoexplicativo de ingeniería de pagos: 28 familias, DEMO local, estados, ledger, conciliación, seguridad y guías de implementación",
            "<b>Psychometrics and Assessment Program:</b> psychometrics-and-assessment-program · 5 instrumentos · 344 ítems · 81 escalas · scoring auditable · currículo: 40 clases (5 escritas) · licencias trazables · Python 3.11–3.13 · 57 tests",
            "<b>RootCause Server:</b> RootCause Server v0.2.0 — plano de control en Rust que defiende servidores y la red que los rodea: superficie expuesta, ráfagas de autenticación, acceso concedido tras la ráfaga, integridad de archivos críticos y silencio del sensor. 18 reglas con evidencia y runbook — nunca ejecuta nada. Consola local sin dependencias web",
            "<b>AWS Desktop Studio:</b> AWS Desktop Studio · 15 integraciones de inventario + 20 tutoriales · AWS CLI, Electron y localhost · Implementación en desarrollo; no acceso universal · Windows",
            "<b>AI Dataset Foundry:</b> AI Dataset Foundry v0.2.0 — factoría local-first para convertir PDF, Word, web, Git, JSON y CSV en datasets auditables para pretraining, fine-tuning, RAG y evaluación · Windows + Android offline",
            "<b>RootCause Blockchain Security:</b> Laboratorio profesional watch-only de blockchain forensics y root cause analysis para Bitcoin, Ethereum y Polygon: TX, direcciones, reconciliación, grafos, timelines e informes con evidencia verificable. CLI + API local, cero dependencias, nunca claves privadas",
            "<b>RootCause Bitcoin Defense:</b> ₿ RootCause Bitcoin Defense v0.3.0 — defensa watch-only y laboratorio forense UTXO: inputs, outputs, fees, change, procedencia, grafo de transacciones y reconciliación contable en regtest. App local, cero dependencias, nunca pide semillas ni usa fondos reales. Verificado en CI",
            "<b>Decentraland Social Arcade:</b> decentraland-social-arcade · Experiencia 3D social nativa de Decentraland · 1 MVP y arquitectura multijuego · SDK7 + ECS + TypeScript · documentación en español · sin pagos ni telemetría",
            "<b>Commerce Operating System:</b> Commerce OS v0.3.0 · demo conceptual guiada en 6 pestañas: catálogo, stock, CRM, pedidos, pagos mock y trazabilidad · Web, Windows y Android · Sin dinero ni SII real",
            "<b>Pañuelo al Viento · Cueca App:</b> Pañuelo al Viento · Academia interactiva de cueca desde los 10 años · 24 clases, Dojo con huellas y espejo, Pañuelo Lab, Escenario guiado y progreso por habilidades · Flutter local-first · Android + Windows · v0.2.0",
            "<b>QEMU/KVM Labs:</b> qemu-kvm-labs · 12 labs de virtualización real · QEMU, KVM, libvirt, cloud-init y vm-manager · Linux + WSL2",
            "<b>Database Systems Labs:</b> Programa abierto de ingeniería de bases de datos · 74 clases en 15 partes · 230 h · Del modelado conceptual a la arquitectura distribuida, la operación y la recuperación para IA · 120 fuentes con ISBN, DOI o norma citadas clase a clase y verificadas en CI · Glosario de 306 términos · El mismo caso resuelto en 27 motores",
            "<b>Video Transcript Studio:</b> Un video, una lista o un CANAL COMPLETO de YouTube → texto con marcas de tiempo. Whisper 100% local: sin API, sin cuenta, sin telemetría. Asistente de 4 etapas en escritorio Windows + panel local en 127.0.0.1 + CLI, con la misma cola. MD, PDF, TXT, SRT, VTT, JSON, MP3, OGG. FFmpeg incluido. Modo oscuro. 89 tests. 🇪🇸",
            "<b>Framework Ecosystems Labs:</b> Laboratorio de clases comparadas: el mismo contrato ejecutable, sin adaptadores, contra Express, FastAPI, Spring Boot, ASP.NET, Django, Rails, Laravel, React, Vue, Svelte y más. 149 clases en 12 partes (70 construidas, 397 casos verificados en CI) · 210 fuentes con ISBN/DOI · seguridad, datos, interfaz",
            "<b>Software Engineering Learning Suite:</b> software-engineering-learning-suite · 480 clases · 360 borradores públicos con práctica, fuentes y navegación · Python + Pages ·",
            "<b>Lifelong Learning Ecosystem:</b> Brújula curricular federada para aprender durante toda la vida · 30 recorridos reales en 6 áreas · programas, laboratorios y apps conectados con mapas visuales, evidencia verificable y un portal offline accesible",
            "<b>Modern Software Engineering Program:</b> Programa de Ingeniería de Software Moderna · 480 clases, 40 partes y 8 etapas · aprendizaje conectado, práctica, evidencia y fuentes · fundamentos → producto → arquitectura → DevOps → IA · Python + Pages ·",
            "<b>Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program:</b> Programa integral en español · 2.077 clases planificadas · 12 áreas · 133 bloques · 24 rutas profesionales · astronomía, astrofísica, ciencias espaciales e ingeniería aeroespacial · estándar pedagógico, trazabilidad y accesibilidad · licencias diferenciadas",
            "<b>Universal API Orchestrator:</b> Gateway autoalojado en FastAPI para conectar correo, mensajería y colaboración: Gmail, Outlook, WhatsApp, Telegram, Slack, Teams, Discord, Twilio y más. 13 servicios y 69 operaciones, OAuth cifrado, webhooks firmados y escrituras con aprobación e idempotencia: consultar nunca autoriza enviar",
            "<b>Applied Data Analysis and Assessment Lab:</b> Laboratorio de análisis aplicado: 14 cuadernos y 20 problemas DTPM con Pandas, Polars, R, SQL y Excel; gráficos, validación cruzada y límites explícitos",
            "<b>Learning Path Datasets:</b> Datasets multiconocimiento en JSONL con procedencia, licencia y evaluación + base vectorial local (NumPy · Qdrant) · primer pack: 1° básico chileno, 16.386 registros · Python 3.11+",
            "<b>Spherex Releases:</b> AstroTrack · SPHEREx · descargas oficiales v0.4.2 · instaladores Windows, macOS, Linux y Android + PWA para iPhone · 7 releases con sumas SHA-256 · Tauri 2 + Capacitor + GitHub Actions · datos NASA/IPAC IRSA · NASA Space Apps 2026 ·",
            "<b>Professional Recruitment Learning Path:</b> Programa aberto em espanhol sobre seleção de pessoas: 391 aulas em 32 blocos e 8 etapas; sem revisão especializada independente",
            "<b>ChromeOS File Explorer:</b> explorador de arquivos de desktop para Chromebook com Linux (Crostini), v0.1.1, Tauri 2 + Rust; validação em equipamento físico pendente",
            "<b>RootCause ChromeOS Inspector:</b> sensor forense local para Chromebook (extensão Manifest V3): pressão de CPU, RAM e discos, 31 testes; não é um antivírus",
            "<b>RootCause Linux Inspector:</b> diagnóstico de estação Linux somente leitura que declara o que não conseguiu inspecionar, 37 testes; versão alfa v0.1.0",
],
        "project_links_title": "Links dos Projetos",
        "project_link_labels": {
            "cloud_gh": "Cloud/AWS (GitHub)", "cloud_gl": "Cloud/AWS (GitLab)",
            "micro": "DevTools Learning Suite", "social": "Social Bot Scheduler",
            "docker": "Docker Labs", "langgraph": "LangGraph",
            "mcp": "MCP + Ollama",
            "unikernel": "Unikernel Labs",
            "chofyai": "ChofyAI Studio",
 "problem": "Problem Driven Systems Lab",
 "python": "Python Data Science Program",
            "claude": "Claude Skills Toolkit",
            "gabysql": "Gabysql",
            "rootcause": "RootCause Mobile Inspector",
            "modern": "Modern Gamedev Program",
            "machine": "Machine Operator Program",
            "rhino": "Rhino Suite",
            "human": "Human Genome Labs",
            "wsl": "Wsl Labs",
            "computational": "Computational Mathematics Program",
            "executive": "Executive Leadership Founder Program",
            "finance": "Finance and Banking Evolution Program",
            "blockchain": "Blockchain Learning Path",
            "universal": "Universal Code Scanner",
            "sandbox": "Sandbox Labs",
            "artificial": "Artificial Intelligence Evolution Program",
            "violin": "Violin Adventure",
            "multi": "Multi Cloud Engineering Program",
            "neural": "Neural Network Training Labs",
            "polyglot": "Polyglot Programming Labs",
            "education": "Education Pedagogy Learning Sciences Program",
            "marketing": "Marketing Sales Growth Evolution Program",
            "guitarra": "Guitarra Adventure",
            "agentic": "Agentic Plugins Toolkit",
            "operational": "Operational AI Agents",
            "empresa": "Empresa Operativa Chile",
            "codex": "Codex Skills Toolkit",
            "chilean": "Chilean School Learning Path",
            "architecture": "Architecture Built Environment Learning Program",
            "pdf": "PDF Reader (Windows · Android)",
            "psychometrics": "Psychometrics and Assessment Program",
            "aws": "AWS Desktop Studio",
            "ai": "AI Dataset Foundry",
            "decentraland": "Decentraland Social Arcade",
            "commerce": "Commerce Operating System",
            "panuelo": "Pañuelo al Viento · Cueca App",
            "qemu": "QEMU/KVM Labs",
            "database": "Database Systems Labs",
            "video": "Video Transcript Studio",
            "framework": "Framework Ecosystems Labs",
            "software": "Software Engineering Learning Suite",
            "lifelong": "Lifelong Learning Ecosystem",
            "astronomy": "Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program",
            "applied": "Applied Data Analysis and Assessment Lab",
            "learning": "Learning Path Datasets",
            "spherex": "Spherex Releases",
            "professional": "Professional Recruitment Learning Path",
            "chromeos": "ChromeOS File Explorer",
},
        "exp_title": "Experi\u00eancia Relevante",
        "exp_main_org": "Plataforma educacional/psicom\u00e9trica (2011\u20132025)",
        "exp_main": [
            "<b>Cargo:</b> Desenvolvedor S\u00eanior / Arquiteto de Software (de facto)",
            "<b>Escopo:</b> Funda\u00e7\u00e3o educacional; solu\u00e7\u00f5es para escolas e equipes de orienta\u00e7\u00e3o",
            "Design, desenvolvimento e manuten\u00e7\u00e3o de plataforma web de avalia\u00e7\u00e3o de alunos",
            "Migra\u00e7\u00e3o tecnol\u00f3gica: PHP 5.4 \u2192 PHP 8.2+, migra\u00e7\u00e3o JS para desempenho",
            "M\u00f3dulos de relat\u00f3rios avan\u00e7ados: PDFs, gr\u00e1ficos, Excel com indicadores psicom\u00e9tricos",
            "Importa\u00e7\u00e3o/migra\u00e7\u00e3o de dados a partir de Excel com valida\u00e7\u00f5es",
            "Automa\u00e7\u00e3o de comunica\u00e7\u00f5es: email em massa (SMTP, Constant Contact), segmenta\u00e7\u00e3o",
            "Suporte de alto n\u00edvel a usu\u00e1rios",
            "<b>Segurança:</b> análise forense de ataques ao servidor, revisão de logs Apache/PHP para detectar atividade anômala de IPs desconhecidos, testes com OWASP ZAP e testes de carga com JMeter",
            "<b>Tecnologias:</b> PHP 5/8, JavaScript, jQuery, HTML, CSS, SQL Server, MySQL, Apache, Linux, LimeSurvey, JMeter, OWASP ZAP",
        ],
        "exp_prev_title": "Experi\u00eancia Anterior",
        "exp_prev": [
            "<b>Governo (CONACE):</b> Sistemas de RH, compras, invent\u00e1rios, relat\u00f3rios PDF/Excel, m\u00f3dulos de seguran\u00e7a",
            "<b>Financeiro/Pagamentos (Transbank, PointPay, Corpvida):</b> Sistemas GSET, faturamento, SQL Server/Oracle, VB6 COM, Crystal Reports",
            "<b>Desenvolvimento web para diversas organiza\u00e7\u00f5es (Giro Ingenier\u00eda, hot\u00e9is, escolas):</b> Sites din\u00e2micos/est\u00e1ticos, intranets, pesquisas, ambientes educacionais",
        ],
        "edu_title": "Educa\u00e7\u00e3o",
        "edu": [
            "Engenharia da Computa\u00e7\u00e3o, Universidad de Tarapac\u00e1, Arica",
            "T\u00e9cnico em Administra\u00e7\u00e3o de Empresas (Marketing), INACAP (Certifica\u00e7\u00e3o SAP User)",
            "Diversos cursos: J2EE, web m\u00f3vel, ciberseguran\u00e7a",
        ],
        "tech_title": "Compet\u00eancias T\u00e9cnicas",
        "tech_header": ["Categoria", "Tecnologias / Ferramentas"],
        "tech_rows": [
            ["Backend", "PHP (4/5/8.x), JavaScript/Node.js, TypeScript, Python (FastAPI), Go, Rust, C#, Ruby"],
            ["Frontend", "HTML, CSS, JavaScript"],
            ["Bancos de Dados", "SQL Server, MySQL/MariaDB, PostgreSQL, MongoDB, Redis, SQLite, DuckDB"],
            ["Servidores/Ambientes", "Docker, Kubernetes, Linux, Windows Server, Apache"],
            ["Cloud/Infraestrutura", "Terraform, AWS (S3, Amplify, CloudFront), OIDC, FinOps/Budgets, CI/CD (GitHub Actions/GitLab CI)"],
            ["Observabilidade", "Prometheus, Grafana"],
            ["Qualidade/Seguran\u00e7a", "Hardening, secret scanning (Gitleaks, TruffleHog), anti-inje\u00e7\u00e3o, Trivy, pip-audit"],
            ["Resili\u00eancia", "Circuit breakers, Idempotency"],
            ["IA/Automa\u00e7\u00e3o", "LangGraph, MCP (Model Context Protocol), Ollama, n8n"],
            ["DX", "Hub CLI, doctor/smoke tests"],
        ],
        "style_title": "Estilo de Trabalho",
        "style": [
            "Orientado a solu\u00e7\u00f5es e ao detalhe",
            "Respons\u00e1vel e comprometido",
            "Boa comunica\u00e7\u00e3o com equipes n\u00e3o t\u00e9cnicas",
            "Aprendizado cont\u00ednuo",
        ],
        "obj_title": "Objetivo Atual",
        "obj": "Integrar uma equipe onde possa contribuir com minha experi\u00eancia em moderniza\u00e7\u00e3o de sistemas, desenvolvimento full-stack e opera\u00e7\u00e3o de plataformas, contribuindo para projetos de alto impacto com foco em qualidade, resili\u00eancia e melhoria cont\u00ednua.",
        "ref_title": "Refer\u00eancias Profissionais",
        "ref_name": "Jean Claude Dupry",
        "ref_role": "Ex-gerente direto",
        "ref_mobile": "Celular: +56 9 9415 6984",
        "footer": "Portf\u00f3lio Profissional \u2014 P\u00e1g.",
    }

    # ──────────────────── ITALIAN ────────────────────
    T["it"] = {
        "subtitle": "Architetto di Soluzioni | Senior Full-Stack | Modernizzazione, Automazione e IA Applicata",
        "contact_labels": {
            "email": "Email", "linkedin": "LinkedIn", "web": "Portfolio Web",
            "github": "GitHub", "gitlab": "GitLab", "country": "Paese",
        },
        "intro_title": "Introduzione Professionale",
        "intro": [
            "Professionista laureato in Ingegneria Informatica, con oltre 16 anni di esperienza nello sviluppo, manutenzione e modernizzazione di soluzioni web per organizzazioni pubbliche e private. Specializzato in sistemi mission-critical, piattaforme complesse, continuit\u00e0 operativa, qualit\u00e0 dei dati e prestazioni.",
            "Ultimi 14 anni specializzati nella progettazione, sviluppo ed evoluzione di una piattaforma educativa/psicometrica. Combinando backend, frontend, database, report avanzati, e recentemente automazione e IA Agentica, con focus su resilienza e osservabilit\u00e0.",
            "Marchio professionale: Modernizzazione Progressiva \u2014 prendere sistemi legacy complessi, comprenderli a fondo ed evolverli verso uno stato moderno, stabile e scalabile utilizzando osservabilit\u00e0 avanzata, resilienza industriale, architettura cloud-native (DevOps/FinOps), garantendo sempre la continuit\u00e0 operativa.",
        ],
        "vp_title": "Proposta di Valore",
        "vp": [
            "Modernizzazione di sistemi legacy (PHP 5.x → PHP 8.x, architetture disaccoppiate)",
            "Progettazione/manutenzione di piattaforme web complesse (moduli multipli, grandi volumi di dati, integrazioni con banche/pagamenti/governo)",
            "Ottimizzazione, Osservabilità, Scalabilità (SQL tuning, dashboard Prometheus/Grafana)",
            "Automazione, Analytics, IA (report PDF/Excel, indicatori, prototipi di IA Agentica)",
            "Cloud e Governance/FinOps (Terraform, OIDC, AWS Budgets)",
            "Developer Experience/DX (Docker Labs, Hub CLI, doctor/smoke tests)",
            "Prospettiva olistica del business (studi in marketing, amministrazione, finanza)",
        ],
        "projects_title": "Progetti Attuali e Focus (Portfolio Pubblico)",
        "projects_intro": "Repository pubblici che dimostrano le capacit\u00e0 attuali:",
        "projects": [
            "<b>Architettura Resiliente &amp; Infrastruttura Immutabile:</b> CI/CD con GitHub Actions/OIDC, Terraform, FinOps/AWS Budgets",
            "<b>Osservabilità &amp; DX:</b> Docker Labs con Prometheus/Grafana, DevTools Learning Suite (Hub CLI), doctor/smoke tests",
            "<b>IA Agentica:</b> LangGraph v4.15 + Ollama (IA locale), 25/25 backend operativi (copertura 100%), audit 8 livelli, Docker/caso, CI/CD hardened",
            "<b>Social Bot Scheduler:</b> Matrice di integrazione 9 assi, 9 motori DB, orchestrazione n8n, Prometheus/Grafana",
            "<b>MCP + Ollama locale:</b> Chat IA locale, strumenti MCP, 100% privato",
            "<b>Unikernel Labs:</b> Control Center Windows — WSL2 + Node.js + WinForms, servizi Unikraft",
            "<b>ChofyAI Studio:</b> Launcher IA locale macOS — Tauri + Rust + React, Apple Silicon",
            "<b>Problem Driven Systems Lab:</b> Laboratorio Docker-first con 12 problemas reales de ingeniería resueltos en 7 stacks (PHP · Python · Node.js · Java · .NET · Go · Rust): rendimiento, observabilidad, resiliencia, modernización legacy y arquitectura — con evidencia operacional verificable",
            "<b>Claude Skills Toolkit:</b> claude-skills-toolkit · 14 skills agentic para Claude Code · security-audit (12 capas: OSV/KEV/EPSS/SAST/…) · python-lint-guard (paridad local↔CI) · python-deps-pinning · version-bump · md-to-doc · yaml-control · md-lint-fix · docker-cleanup · Zero-deps por defecto · Cross-platform",
            "<b>Gabysql:</b> GabySQL · Base de datos embebida en Rust, multiplataforma, archivo único .db, WAL, API HTTP/JSON y admin web liviano. Diseñada para entornos embebidos y edge",
            "<b>Python Data Science Program:</b> Python Data Science Program v3.11.0 · 232 clases en 9 partes (100%) · App Windows Qt nativa (PySide6) con la clase en HTML + APK Android con las 232 clases embebidas + lab Python (Flask+Jupyter real) · Currículo Python/Polars, ML+Optuna/SHAP, DL (PyTorch/LLMs/LoRA-DPO/MCP/agentes/multimodal/JAX), estadística+causalidad, MLOps, ética, capstones",
            "<b>Automa · PC Orchestrator v0.2.0:</b> Orquestador local de acciones efectivas sobre Windows · 20 flows declarativos JSON que abren ventanas reales, interactúan con DOM, capturan evidencia · Panel local 127.0.0.1 (pywebview + PyInstaller) · Python 3.10+, Playwright (headless/visible), SQLite historial, OCR/visión, uv packaging, 115 pytest tests, instalador Windows firmado · Local-first",
            "<b>RootCause · Windows Inspector v0.11.0:</b> Diagnóstico forense para Windows 10/11 escrito en Rust (edition 2024) · Descubre qué proceso, servicio, carpeta, conexión o traza ETL degrada el equipo · 5 ediciones publicadas: GUI Setup.exe, Portable .zip, CLI single-binary rootcause.exe, módulo PowerShell .psm1, extensión VS Code .vsix · ETW · WPR · SHA256SUMS por release · Diagnóstico primero, intervención después",
            "<b>RootCause Mobile Inspector:</b> RootCause Mobile v0.8.0 — sensor forense de diagnóstico para Android e iOS (Flutter). Compara cada app consigo misma para detectar consumo anómalo, señala stalkerware activo y distingue permisos concedidos de los solo pedidos. Evidencia PDF, 5 idiomas. Sin permiso INTERNET: telemetría cero, verificada en cada build",
            "<b>Modern Gamedev Program:</b> El programa de desarrollo de videojuegos más completo en español — 352 clases en 22 partes, de fundamentos a nivel profesional. 2D/3D, física, shaders, IA, audio, multijugador, VR/AR, optimización y producción; más especialización en ingeniería: sistemas de gameplay, backend, IA generativa y motores. Godot · Unity · Unreal",
            "<b>Modern Cybersecurity Program:</b> El programa de ciberseguridad más completo en español — 340 clases, 19 partes, de fundamentos a nivel experto. Laboratorios Docker, retos CTF, autoevaluaciones, guías PDF/PPTX y mapeo a 7 certificaciones (Security+, PenTest+, CySA+, OSCP, CISSP, BTL1, SANS) con 86–92% de cobertura",
            "<b>Machine Operator Program:</b> Base documental del Programa de Operación y Simulación de Máquinas — mandos, instrumentos, historia, reglamentos y diseño de simulación de motos, autos, buses, grúas, buques, aeronaves y naves espaciales, con foco educativo y de seguridad",
            "<b>Rhino Suite:</b> Rhino Suite · Suite ofimática web y de escritorio construida desde cero — editor de documentos con modelo estructurado, motores Rust/WASM + motor TypeScript compatible, API Go, intercambio DOCX/ODT y monorepo evolutivo por fases",
            "<b>Human Genome Labs:</b> Human Genome Labs v1.0 · Plataforma científica evolutiva y reproducible para genética molecular y genómica · Núcleo TypeScript: secuencias, traducción, ORF, variantes y G-cuádruplex · Contratos ScientificResult · FASTA/GFF3/VCF · Módulos con madurez y evidencia explícitas · CLI + lab web PWA + juego",
            "<b>Wsl Labs:</b> WSL Container Center · Levanta y controla contenedores en Windows con wslc, el motor de contenedores nativo de WSL — 12 casos reales portados de docker-labs, panel de control + launcher. Sin Docker Desktop",
            "<b>Computational Mathematics Program:</b> Matemática computacional en español · 18 partes · 360 clases en 5 etapas: de contar con los dedos a reproducir un paper · 360 demostraciones deterministas verificadas en CI · sin dependencias para aprender · 1080 notebooks · 489 términos de glosario · manual completo en PDF",
            "<b>Modern Business Creation Program:</b> Programa de 24 partes y 336 clases para crear y operar una empresa real en Chile: de la idea a la constitución, el SII, la operación, la crisis y la salida. Con 360 diagramas, glosario de 1.251 términos y manual de 1.541 páginas en PDF",
            "<b>Executive Leadership Founder Program:</b> Programa ejecutivo abierto de 288 clases en 24 partes · 720 h · De asumir tu primer resultado a dirigir una empresa y crear la tuya: liderazgo, equipos, talento, operaciones, KPI/OKR, finanzas, ventas, marketing, producto, estrategia, riesgo, IA, directorio, M&A y founder track Chile · 24 casos, 96 labs y 39 plantillas",
            "<b>Finance and Banking Evolution Program:</b> Programa abierto de 356 clases en 23 partes · 534 h · De calcular un porcentaje a construir y defender un banco digital: matemática financiera, contabilidad NIIF, crédito, riesgos, Basilea III, cumplimiento, finanzas abiertas, pagos transfronterizos, DLT, stablecoins, tokenización y MiCA · 26 casos y fuentes oficiales verificables en cada clase",
            "<b>Blockchain Learning Path:</b> Blockchain Learning Path v0.9.0 · Programa en español: 28 módulos de cero a la infraestructura financiera programable — cripto, Bitcoin, EVM, contratos, seguridad, L2, ZK, DeFi, dinero y liquidación, stablecoins, CBDC/MDBC, pagos y FX, tokenización, RWA, mercados de capitales, custodia y regulación. 70 prácticas, 186 pruebas, apps offline",
            "<b>Universal Code Scanner:</b> Universal Code Scanner v1.1.0 — Lector Flutter de códigos QR y de barras que interpreta antes de actuar: 16 señales de riesgo locales por URL, confirmación explícita, historial e inventario cifrados con AES-256-GCM. Estado de escaneo siempre visible y tono propio de lectura. Android · iOS · macOS · PWA. Telemetría cero",
            "<b>Sandbox Labs:</b> Laboratorio de aislamiento en Linux: ejecuta código, archivos y modelos de negocio ajenos bajo políticas declaradas, y emite evidencia firmada de qué controles se aplicaron de verdad en tu equipo. 36 casos en dos familias — sandboxes técnicos y mercado de capitales con dinero simulado. Experimental y educativo, no un producto de seguridad",
            "<b>Artificial Intelligence Evolution Program:</b> AI Evolution Program v0.2.0 · 180 clases en 15 partes con materia completa · 540 notebooks con ejercicios y soluciones · PDFs por parte + programa completo (~1.100 pags) · La evolución de la IA en español: simbólica, ML, deep learning, LLMs, RAG, agentes, MLOps, seguridad y frontera",
            "<b>RootCause Web Inspector:</b> RootCause Web Inspector v0.1.0 — sensor forense de la superficie del navegador: cookies, sesiones de correo, extensiones, descargas y permisos de sitio. Panel local en 127.0.0.1, extension MV3, CERO dependencias y cero telemetria verificada en CI. Hermano de las ediciones Windows (Rust) y Mobile (Flutter)",
            "<b>Violin Adventure:</b> Mi Aventura con el Violín · App educativa para aprender violín desde los 10 años · 24 lecciones en 6 mundos, afinador cromático, metrónomo y práctica guiada · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.3.0, instaladores firmados en Releases",
            "<b>Multi Cloud Engineering Program:</b> Multi-Cloud Engineering Program v2.0.0 · 288 clases en 24 partes · 1.288 horas · El programa de ingeniería multi-cloud más completo en español: AWS, Azure, GCP, Kubernetes, Terraform, SRE, FinOps y arquitectura de sistemas · Manual PDF de 1.220 páginas, 288 labs deterministas con evidencia JSON, CLI con certificado y portal PWA.",
            "<b>Neural Network Training Labs:</b> Neural Network Training Labs v1.0 · 31 rutas (25 labs + 6 especializaciones) · 93 notebooks · Ciclo completo de ingeniería de IA con datasets públicos reales: sellado de test, registro champion/challenger, API de inferencia, ONNX/INT8/edge, DDP/FSDP2 y cadena de suministro (SBOM/SHA-256). PyTorch · Python 3.11–3.13",
            "<b>Polyglot Programming Labs:</b> El programa de programación comparada en español — 176 clases en 12 partes. Un concepto, 10 lenguajes del núcleo (Python, JS, TS, Java, C#, Go, Rust, C, SQL, PHP) verificados en CI, y un Atlas de ~40 familias. Aprende el concepto una vez y reconócelo en cualquier lenguaje",
                    "<b>Education Pedagogy Learning Sciences Program:</b> Pedagogía, Docencia y Ciencias del Aprendizaje v2.0.0 · 300 clases en 25 partes · El programa de formación pedagógica más completo en español: aprendizaje, didáctica, inclusión, currículum, evaluación, convivencia, IA educativa y liderazgo · Evidencia declarada por clase, 14 rutas por rol, 60 actividades de aula y portal offline 🇨🇱",
            "<b>Marketing Sales Growth Evolution Program:</b> Marketing, Sales & Growth Evolution Program v1.0.0 · 336 clases en 24 partes · El programa de marketing, ventas y crecimiento más completo en español: posicionamiento, pricing, venta consultiva, RevOps, growth, analítica e IA comercial · 1.344 conceptos, 1.008 métricas, 96 obras, 17 rutas por rol y portal offline 🇨🇱",
            "<b>Guitarra Adventure:</b> Mi Aventura con la Guitarra · App educativa para aprender guitarra desde los 10 años · 24 lecciones en 6 mundos, afinador de 6 cuerdas, metrónomo sin deriva y 11 notas grabadas de guitarra real · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.0.0 con instaladores en Releases",
            "<b>Agentic Plugins Toolkit:</b> agentic-plugins-toolkit · 6 plugins agénticos para Claude Code, OpenAI/Codex, Copilot, Gemini y MCP · repository-engineering · legacy-modernization · learning-program-studio · product-evolution · portfolio-governance · rootcause-response · 69 vistas generadas sin drift · Zero-deps",
            "<b>Operational AI Agents:</b> operational-ai-agents · 13 agentes para Claude Code · repository-evolution · legacy-modernization · curriculum-evolution · portfolio-publication · security-remediation · incident-root-cause · professional-profile · Contrato + gates humanos + evidencia verificable · 39 evals deterministas · Zero-deps · Cross-platform",
            "<b>Empresa Operativa Chile:</b> v1.4.0 · Crear, operar y controlar una empresa chilena a través del tiempo: constitución con evidencia, capital y CPT, patente municipal con su base legal, IVA/PPM, F29, cierre anual inmutable y auditoría. Guía, manual y glosario dentro de la app. Android, Windows y navegador. Reglas con fuente oficial. Cero telemetría. 🇨🇱",
            "<b>RootCause macOS Inspector:</b> RootCause macOS Inspector v0.1.0 — sensor forense de ciberseguridad para macOS (Rust): persistencia launchd, Gatekeeper, SIP, FileVault, XProtect, permisos TCC, procesos con firma y vecinos de red. Compara cada superficie con un estado bueno conocido y explica qué cambió, con evidencia. Telemetría: cero. Hermano de Windows, Web y Mobile",
            "<b>Codex Skills Toolkit:</b> codex-skills-toolkit · 19 Agent Skills para Codex · seguridad y supply chain · preflight y flujos funcionales · resiliencia y estado · evidencia de release · Python-first · pnpm · Cross-platform",
            "<b>RootCause QR Inspector:</b> rootcause-qr-inspector · 26 señales locales y 107 pruebas · cámara, imágenes y PDF · evidencia redactada · Flutter/Dart · local-first y telemetría cero · APK Android v0.1.4 publicado",
            "<b>Chilean School Learning Path:</b> 🇨🇱 Matemática y Lenguaje de 1° básico completos: 214 clases en 46 OA · 12.997 propuestas y 2.823 OA · fuentes MINEDUC, evaluación y dificultades de aula · Python + HTML · GitHub Pages",
            "<b>Architecture Built Environment Learning Program:</b> architecture-built-environment-learning-program · 680 clases en 68 partes y 2 fases · 12 rutas · 622 fuentes trazadas · Markdown, lector offline y GitHub Pages · Python · Español",
            "<b>PDF Reader (Windows · Android):</b> PDF Reader v0.3.1 · lector PDF Android-first local y de solo lectura · navegación sin saltos, miniaturas acotadas e historial reabrible · Android 7+, Windows y Web · cero cuentas, permisos sensibles y telemetría · APK firmado",
            "<b>Universal Payments Engineering Lab:</b> Laboratorio autoexplicativo de ingeniería de pagos: 28 familias, DEMO local, estados, ledger, conciliación, seguridad y guías de implementación",
            "<b>Psychometrics and Assessment Program:</b> psychometrics-and-assessment-program · 5 instrumentos · 344 ítems · 81 escalas · scoring auditable · currículo: 40 clases (5 escritas) · licencias trazables · Python 3.11–3.13 · 57 tests",
            "<b>RootCause Server:</b> RootCause Server v0.2.0 — plano de control en Rust que defiende servidores y la red que los rodea: superficie expuesta, ráfagas de autenticación, acceso concedido tras la ráfaga, integridad de archivos críticos y silencio del sensor. 18 reglas con evidencia y runbook — nunca ejecuta nada. Consola local sin dependencias web",
            "<b>AWS Desktop Studio:</b> AWS Desktop Studio · 15 integraciones de inventario + 20 tutoriales · AWS CLI, Electron y localhost · Implementación en desarrollo; no acceso universal · Windows",
            "<b>AI Dataset Foundry:</b> AI Dataset Foundry v0.2.0 — factoría local-first para convertir PDF, Word, web, Git, JSON y CSV en datasets auditables para pretraining, fine-tuning, RAG y evaluación · Windows + Android offline",
            "<b>RootCause Blockchain Security:</b> Laboratorio profesional watch-only de blockchain forensics y root cause analysis para Bitcoin, Ethereum y Polygon: TX, direcciones, reconciliación, grafos, timelines e informes con evidencia verificable. CLI + API local, cero dependencias, nunca claves privadas",
            "<b>RootCause Bitcoin Defense:</b> ₿ RootCause Bitcoin Defense v0.3.0 — defensa watch-only y laboratorio forense UTXO: inputs, outputs, fees, change, procedencia, grafo de transacciones y reconciliación contable en regtest. App local, cero dependencias, nunca pide semillas ni usa fondos reales. Verificado en CI",
            "<b>Decentraland Social Arcade:</b> decentraland-social-arcade · Experiencia 3D social nativa de Decentraland · 1 MVP y arquitectura multijuego · SDK7 + ECS + TypeScript · documentación en español · sin pagos ni telemetría",
            "<b>Commerce Operating System:</b> Commerce OS v0.3.0 · demo conceptual guiada en 6 pestañas: catálogo, stock, CRM, pedidos, pagos mock y trazabilidad · Web, Windows y Android · Sin dinero ni SII real",
            "<b>Pañuelo al Viento · Cueca App:</b> Pañuelo al Viento · Academia interactiva de cueca desde los 10 años · 24 clases, Dojo con huellas y espejo, Pañuelo Lab, Escenario guiado y progreso por habilidades · Flutter local-first · Android + Windows · v0.2.0",
            "<b>QEMU/KVM Labs:</b> qemu-kvm-labs · 12 labs de virtualización real · QEMU, KVM, libvirt, cloud-init y vm-manager · Linux + WSL2",
            "<b>Database Systems Labs:</b> Programa abierto de ingeniería de bases de datos · 74 clases en 15 partes · 230 h · Del modelado conceptual a la arquitectura distribuida, la operación y la recuperación para IA · 120 fuentes con ISBN, DOI o norma citadas clase a clase y verificadas en CI · Glosario de 306 términos · El mismo caso resuelto en 27 motores",
            "<b>Video Transcript Studio:</b> Un video, una lista o un CANAL COMPLETO de YouTube → texto con marcas de tiempo. Whisper 100% local: sin API, sin cuenta, sin telemetría. Asistente de 4 etapas en escritorio Windows + panel local en 127.0.0.1 + CLI, con la misma cola. MD, PDF, TXT, SRT, VTT, JSON, MP3, OGG. FFmpeg incluido. Modo oscuro. 89 tests. 🇪🇸",
            "<b>Framework Ecosystems Labs:</b> Laboratorio de clases comparadas: el mismo contrato ejecutable, sin adaptadores, contra Express, FastAPI, Spring Boot, ASP.NET, Django, Rails, Laravel, React, Vue, Svelte y más. 149 clases en 12 partes (70 construidas, 397 casos verificados en CI) · 210 fuentes con ISBN/DOI · seguridad, datos, interfaz",
            "<b>Software Engineering Learning Suite:</b> software-engineering-learning-suite · 480 clases · 360 borradores públicos con práctica, fuentes y navegación · Python + Pages ·",
            "<b>Lifelong Learning Ecosystem:</b> Brújula curricular federada para aprender durante toda la vida · 30 recorridos reales en 6 áreas · programas, laboratorios y apps conectados con mapas visuales, evidencia verificable y un portal offline accesible",
            "<b>Modern Software Engineering Program:</b> Programa de Ingeniería de Software Moderna · 480 clases, 40 partes y 8 etapas · aprendizaje conectado, práctica, evidencia y fuentes · fundamentos → producto → arquitectura → DevOps → IA · Python + Pages ·",
            "<b>Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program:</b> Programa integral en español · 2.077 clases planificadas · 12 áreas · 133 bloques · 24 rutas profesionales · astronomía, astrofísica, ciencias espaciales e ingeniería aeroespacial · estándar pedagógico, trazabilidad y accesibilidad · licencias diferenciadas",
            "<b>Universal API Orchestrator:</b> Gateway autoalojado en FastAPI para conectar correo, mensajería y colaboración: Gmail, Outlook, WhatsApp, Telegram, Slack, Teams, Discord, Twilio y más. 13 servicios y 69 operaciones, OAuth cifrado, webhooks firmados y escrituras con aprobación e idempotencia: consultar nunca autoriza enviar",
            "<b>Applied Data Analysis and Assessment Lab:</b> Laboratorio de análisis aplicado: 14 cuadernos y 20 problemas DTPM con Pandas, Polars, R, SQL y Excel; gráficos, validación cruzada y límites explícitos",
            "<b>Learning Path Datasets:</b> Datasets multiconocimiento en JSONL con procedencia, licencia y evaluación + base vectorial local (NumPy · Qdrant) · primer pack: 1° básico chileno, 16.386 registros · Python 3.11+",
            "<b>Spherex Releases:</b> AstroTrack · SPHEREx · descargas oficiales v0.4.2 · instaladores Windows, macOS, Linux y Android + PWA para iPhone · 7 releases con sumas SHA-256 · Tauri 2 + Capacitor + GitHub Actions · datos NASA/IPAC IRSA · NASA Space Apps 2026 ·",
            "<b>Professional Recruitment Learning Path:</b> Programma aperto in spagnolo sulla selezione del personale: 391 lezioni in 32 blocchi e 8 tappe; senza revisione indipendente di esperti",
            "<b>ChromeOS File Explorer:</b> esplora file desktop per Chromebook con Linux (Crostini), v0.1.1, Tauri 2 + Rust; convalida su dispositivo fisico in sospeso",
            "<b>RootCause ChromeOS Inspector:</b> sensore forense locale per Chromebook (estensione Manifest V3): pressione di CPU, RAM e dischi, 31 test; non è un antivirus",
            "<b>RootCause Linux Inspector:</b> diagnostica in sola lettura di postazioni Linux che dichiara ciò che non ha potuto ispezionare, 37 test; versione alfa v0.1.0",
],
        "project_links_title": "Link dei Progetti",
        "project_link_labels": {
            "cloud_gh": "Cloud/AWS (GitHub)", "cloud_gl": "Cloud/AWS (GitLab)",
            "micro": "DevTools Learning Suite", "social": "Social Bot Scheduler",
            "docker": "Docker Labs", "langgraph": "LangGraph",
            "mcp": "MCP + Ollama",
            "unikernel": "Unikernel Labs",
            "chofyai": "ChofyAI Studio",
 "problem": "Problem Driven Systems Lab",
 "python": "Python Data Science Program",
            "claude": "Claude Skills Toolkit",
            "gabysql": "Gabysql",
            "rootcause": "RootCause Mobile Inspector",
            "modern": "Modern Gamedev Program",
            "machine": "Machine Operator Program",
            "rhino": "Rhino Suite",
            "human": "Human Genome Labs",
            "wsl": "Wsl Labs",
            "computational": "Computational Mathematics Program",
            "executive": "Executive Leadership Founder Program",
            "finance": "Finance and Banking Evolution Program",
            "blockchain": "Blockchain Learning Path",
            "universal": "Universal Code Scanner",
            "sandbox": "Sandbox Labs",
            "artificial": "Artificial Intelligence Evolution Program",
            "violin": "Violin Adventure",
            "multi": "Multi Cloud Engineering Program",
            "neural": "Neural Network Training Labs",
            "polyglot": "Polyglot Programming Labs",
            "education": "Education Pedagogy Learning Sciences Program",
            "marketing": "Marketing Sales Growth Evolution Program",
            "guitarra": "Guitarra Adventure",
            "agentic": "Agentic Plugins Toolkit",
            "operational": "Operational AI Agents",
            "empresa": "Empresa Operativa Chile",
            "codex": "Codex Skills Toolkit",
            "chilean": "Chilean School Learning Path",
            "architecture": "Architecture Built Environment Learning Program",
            "pdf": "PDF Reader (Windows · Android)",
            "psychometrics": "Psychometrics and Assessment Program",
            "aws": "AWS Desktop Studio",
            "ai": "AI Dataset Foundry",
            "decentraland": "Decentraland Social Arcade",
            "commerce": "Commerce Operating System",
            "panuelo": "Pañuelo al Viento · Cueca App",
            "qemu": "QEMU/KVM Labs",
            "database": "Database Systems Labs",
            "video": "Video Transcript Studio",
            "framework": "Framework Ecosystems Labs",
            "software": "Software Engineering Learning Suite",
            "lifelong": "Lifelong Learning Ecosystem",
            "astronomy": "Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program",
            "applied": "Applied Data Analysis and Assessment Lab",
            "learning": "Learning Path Datasets",
            "spherex": "Spherex Releases",
            "professional": "Professional Recruitment Learning Path",
            "chromeos": "ChromeOS File Explorer",
},
        "exp_title": "Esperienza Rilevante",
        "exp_main_org": "Piattaforma educativa/psicometrica (2011\u20132025)",
        "exp_main": [
            "<b>Ruolo:</b> Sviluppatore Senior / Architetto Software (de facto)",
            "<b>Ambito:</b> Fondazione educativa; soluzioni per scuole e team di orientamento",
            "Progettazione, sviluppo e manutenzione di piattaforma web di valutazione studenti",
            "Migrazione tecnologica: PHP 5.4 \u2192 PHP 8.2+, migrazione JS per le prestazioni",
            "Moduli di reportistica avanzata: PDF, grafici, Excel con indicatori psicometrici",
            "Importazione/migrazione dati da Excel con validazioni",
            "Automazione comunicazioni: email di massa (SMTP, Constant Contact), segmentazione",
            "Supporto di alto livello agli utenti",
            "<b>Sicurezza:</b> analisi forense di attacchi al server, revisione dei log Apache/PHP per rilevare attività anomale da IP sconosciuti, test con OWASP ZAP e test di carico con JMeter",
            "<b>Tecnologie:</b> PHP 5/8, JavaScript, jQuery, HTML, CSS, SQL Server, MySQL, Apache, Linux, LimeSurvey, JMeter, OWASP ZAP",
        ],
        "exp_prev_title": "Esperienza Precedente",
        "exp_prev": [
            "<b>Governo (CONACE):</b> Sistemi HR, approvvigionamento, inventari, report PDF/Excel, moduli di sicurezza",
            "<b>Finanziario/Pagamenti (Transbank, PointPay, Corpvida):</b> Sistemi GSET, fatturazione, SQL Server/Oracle, VB6 COM, Crystal Reports",
            "<b>Sviluppo web per diverse organizzazioni (Giro Ingenier\u00eda, hotel, scuole):</b> Siti dinamici/statici, intranet, sondaggi, ambienti educativi",
        ],
        "edu_title": "Istruzione",
        "edu": [
            "Ingegneria Informatica, Universidad de Tarapac\u00e1, Arica",
            "Tecnico in Amministrazione Aziendale (Marketing), INACAP (Certificazione SAP User)",
            "Vari corsi: J2EE, web mobile, cybersecurity",
        ],
        "tech_title": "Competenze Tecniche",
        "tech_header": ["Categoria", "Tecnologie / Strumenti"],
        "tech_rows": [
            ["Backend", "PHP (4/5/8.x), JavaScript/Node.js, TypeScript, Python (FastAPI), Go, Rust, C#, Ruby"],
            ["Frontend", "HTML, CSS, JavaScript"],
            ["Database", "SQL Server, MySQL/MariaDB, PostgreSQL, MongoDB, Redis, SQLite, DuckDB"],
            ["Server/Ambienti", "Docker, Kubernetes, Linux, Windows Server, Apache"],
            ["Cloud/Infrastruttura", "Terraform, AWS (S3, Amplify, CloudFront), OIDC, FinOps/Budgets, CI/CD (GitHub Actions/GitLab CI)"],
            ["Osservabilit\u00e0", "Prometheus, Grafana"],
            ["Qualit\u00e0/Sicurezza", "Hardening, secret scanning (Gitleaks, TruffleHog), anti-injection, Trivy, pip-audit"],
            ["Resilienza", "Circuit breakers, Idempotency"],
            ["IA/Automazione", "LangGraph, MCP (Model Context Protocol), Ollama, n8n"],
            ["DX", "Hub CLI, doctor/smoke tests"],
        ],
        "style_title": "Stile di Lavoro",
        "style": [
            "Orientato alle soluzioni e ai dettagli",
            "Responsabile e impegnato",
            "Buona comunicazione con team non tecnici",
            "Apprendimento continuo",
        ],
        "obj_title": "Obiettivo Attuale",
        "obj": "Unirmi a un team dove possa contribuire con la mia esperienza nella modernizzazione dei sistemi, sviluppo full-stack e gestione delle piattaforme, contribuendo a progetti ad alto impatto con focus su qualit\u00e0, resilienza e miglioramento continuo.",
        "ref_title": "Referenze Professionali",
        "ref_name": "Jean Claude Dupry",
        "ref_role": "Ex responsabile diretto",
        "ref_mobile": "Cellulare: +56 9 9415 6984",
        "footer": "Portfolio Professionale \u2014 Pag.",
    }

    # ──────────────────── FRENCH ─────────────────────
    T["fr"] = {
        "subtitle": "Architecte de Solutions | Senior Full-Stack | Modernisation, Automatisation et IA Appliquée",
        "contact_labels": {
            "email": "Email", "linkedin": "LinkedIn", "web": "Portfolio Web",
            "github": "GitHub", "gitlab": "GitLab", "country": "Pays",
        },
        "intro_title": "Introduction Professionnelle",
        "intro": [
            "Professionnel dipl\u00f4m\u00e9 en Ing\u00e9nierie Informatique, avec plus de 16 ans d\u2019exp\u00e9rience dans le d\u00e9veloppement, la maintenance et la modernisation de solutions web pour des organisations publiques et priv\u00e9es. Sp\u00e9cialis\u00e9 dans les syst\u00e8mes critiques, les plateformes complexes, la continuit\u00e9 op\u00e9rationnelle, la qualit\u00e9 des donn\u00e9es et la performance.",
            "Derni\u00e8res 14 ann\u00e9es sp\u00e9cialis\u00e9es dans la conception, le d\u00e9veloppement et l\u2019\u00e9volution d\u2019une plateforme \u00e9ducative/psychom\u00e9trique. Combinant backend, frontend, bases de donn\u00e9es, rapports avanc\u00e9s, et r\u00e9cemment automatisation et IA Agentique, avec un focus sur la r\u00e9silience et l\u2019observabilit\u00e9.",
            "Marque professionnelle : Modernisation Progressive \u2014 prendre des syst\u00e8mes legacy complexes, les comprendre en profondeur et les faire \u00e9voluer vers un \u00e9tat moderne, stable et \u00e9volutif en utilisant l\u2019observabilit\u00e9 avanc\u00e9e, la r\u00e9silience industrielle, l\u2019architecture cloud-native (DevOps/FinOps), tout en assurant la continuit\u00e9 op\u00e9rationnelle.",
        ],
        "vp_title": "Proposition de Valeur",
        "vp": [
            "Modernisation de systèmes legacy (PHP 5.x → PHP 8.x, architectures découplées)",
            "Conception/maintenance de plateformes web complexes (modules multiples, grands volumes de données, intégrations banques/paiements/gouvernement)",
            "Optimisation, Observabilité, Scalabilité (SQL tuning, tableaux de bord Prometheus/Grafana)",
            "Automatisation, Analytics, IA (rapports PDF/Excel, indicateurs, prototypes d’IA Agentique)",
            "Cloud et Gouvernance/FinOps (Terraform, OIDC, AWS Budgets)",
            "Developer Experience/DX (Docker Labs, Hub CLI, doctor/smoke tests)",
            "Perspective holistique des affaires (études en marketing, administration, finance)",
        ],
        "projects_title": "Projets Actuels et Focus (Portfolio Public)",
        "projects_intro": "D\u00e9p\u00f4ts publics d\u00e9montrant les capacit\u00e9s actuelles :",
        "projects": [
            "<b>Architecture Résiliente &amp; Infrastructure Immuable :</b> CI/CD avec GitHub Actions/OIDC, Terraform, FinOps/AWS Budgets",
            "<b>Observabilité &amp; DX :</b> Docker Labs avec Prometheus/Grafana, DevTools Learning Suite (Hub CLI), doctor/smoke tests",
            "<b>IA Agentique :</b> LangGraph v4.15 + Ollama (IA locale), 25/25 backends opérationnels (couverture 100%), audit 8 couches, Docker/cas, CI/CD hardened",
            "<b>Social Bot Scheduler :</b> Matrice d’intégration 9 axes, 9 moteurs BD, orchestration n8n, Prometheus/Grafana",
            "<b>MCP + Ollama local :</b> Chat IA local, outils MCP, 100% privé",
            "<b>Unikernel Labs :</b> Control Center Windows — WSL2 + Node.js + WinForms, services Unikraft",
            "<b>ChofyAI Studio :</b> Lanceur IA locale macOS — Tauri + Rust + React, Apple Silicon",
            "<b>Problem Driven Systems Lab:</b> Laboratorio Docker-first con 12 problemas reales de ingeniería resueltos en 7 stacks (PHP · Python · Node.js · Java · .NET · Go · Rust): rendimiento, observabilidad, resiliencia, modernización legacy y arquitectura — con evidencia operacional verificable",
            "<b>Claude Skills Toolkit:</b> claude-skills-toolkit · 14 skills agentic para Claude Code · security-audit (12 capas: OSV/KEV/EPSS/SAST/…) · python-lint-guard (paridad local↔CI) · python-deps-pinning · version-bump · md-to-doc · yaml-control · md-lint-fix · docker-cleanup · Zero-deps por defecto · Cross-platform",
            "<b>Gabysql :</b> GabySQL · Base de datos embebida en Rust, multiplataforma, archivo único .db, WAL, API HTTP/JSON y admin web liviano. Diseñada para entornos embebidos y edge",
            "<b>Python Data Science Program:</b> Python Data Science Program v3.11.0 · 232 clases en 9 partes (100%) · App Windows Qt nativa (PySide6) con la clase en HTML + APK Android con las 232 clases embebidas + lab Python (Flask+Jupyter real) · Currículo Python/Polars, ML+Optuna/SHAP, DL (PyTorch/LLMs/LoRA-DPO/MCP/agentes/multimodal/JAX), estadística+causalidad, MLOps, ética, capstones",
            "<b>Automa · PC Orchestrator v0.2.0 :</b> Orquestador local de acciones efectivas sobre Windows · 20 flows declarativos JSON que abren ventanas reales, interactúan con DOM, capturan evidencia · Panel local 127.0.0.1 (pywebview + PyInstaller) · Python 3.10+, Playwright (headless/visible), SQLite historial, OCR/visión, uv packaging, 115 pytest tests, instalador Windows firmado · Local-first",
            "<b>RootCause · Windows Inspector v0.11.0 :</b> Diagnóstico forense para Windows 10/11 escrito en Rust (edition 2024) · Descubre qué proceso, servicio, carpeta, conexión o traza ETL degrada el equipo · 5 ediciones publicadas: GUI Setup.exe, Portable .zip, CLI single-binary rootcause.exe, módulo PowerShell .psm1, extensión VS Code .vsix · ETW · WPR · SHA256SUMS por release · Diagnóstico primero, intervención después",
            "<b>RootCause Mobile Inspector:</b> RootCause Mobile v0.8.0 — sensor forense de diagnóstico para Android e iOS (Flutter). Compara cada app consigo misma para detectar consumo anómalo, señala stalkerware activo y distingue permisos concedidos de los solo pedidos. Evidencia PDF, 5 idiomas. Sin permiso INTERNET: telemetría cero, verificada en cada build",
            "<b>Modern Gamedev Program:</b> El programa de desarrollo de videojuegos más completo en español — 352 clases en 22 partes, de fundamentos a nivel profesional. 2D/3D, física, shaders, IA, audio, multijugador, VR/AR, optimización y producción; más especialización en ingeniería: sistemas de gameplay, backend, IA generativa y motores. Godot · Unity · Unreal",
            "<b>Modern Cybersecurity Program :</b> El programa de ciberseguridad más completo en español — 340 clases, 19 partes, de fundamentos a nivel experto. Laboratorios Docker, retos CTF, autoevaluaciones, guías PDF/PPTX y mapeo a 7 certificaciones (Security+, PenTest+, CySA+, OSCP, CISSP, BTL1, SANS) con 86–92% de cobertura",
            "<b>Machine Operator Program :</b> Base documental del Programa de Operación y Simulación de Máquinas — mandos, instrumentos, historia, reglamentos y diseño de simulación de motos, autos, buses, grúas, buques, aeronaves y naves espaciales, con foco educativo y de seguridad",
            "<b>Rhino Suite :</b> Rhino Suite · Suite ofimática web y de escritorio construida desde cero — editor de documentos con modelo estructurado, motores Rust/WASM + motor TypeScript compatible, API Go, intercambio DOCX/ODT y monorepo evolutivo por fases",
            "<b>Human Genome Labs :</b> Human Genome Labs v1.0 · Plataforma científica evolutiva y reproducible para genética molecular y genómica · Núcleo TypeScript: secuencias, traducción, ORF, variantes y G-cuádruplex · Contratos ScientificResult · FASTA/GFF3/VCF · Módulos con madurez y evidencia explícitas · CLI + lab web PWA + juego",
            "<b>Wsl Labs :</b> WSL Container Center · Levanta y controla contenedores en Windows con wslc, el motor de contenedores nativo de WSL — 12 casos reales portados de docker-labs, panel de control + launcher. Sin Docker Desktop",
            "<b>Computational Mathematics Program :</b> Matemática computacional en español · 18 partes · 360 clases en 5 etapas: de contar con los dedos a reproducir un paper · 360 demostraciones deterministas verificadas en CI · sin dependencias para aprender · 1080 notebooks · 489 términos de glosario · manual completo en PDF",
            "<b>Modern Business Creation Program :</b> Programa de 24 partes y 336 clases para crear y operar una empresa real en Chile: de la idea a la constitución, el SII, la operación, la crisis y la salida. Con 360 diagramas, glosario de 1.251 términos y manual de 1.541 páginas en PDF",
            "<b>Executive Leadership Founder Program :</b> Programa ejecutivo abierto de 288 clases en 24 partes · 720 h · De asumir tu primer resultado a dirigir una empresa y crear la tuya: liderazgo, equipos, talento, operaciones, KPI/OKR, finanzas, ventas, marketing, producto, estrategia, riesgo, IA, directorio, M&A y founder track Chile · 24 casos, 96 labs y 39 plantillas",
            "<b>Finance and Banking Evolution Program :</b> Programa abierto de 356 clases en 23 partes · 534 h · De calcular un porcentaje a construir y defender un banco digital: matemática financiera, contabilidad NIIF, crédito, riesgos, Basilea III, cumplimiento, finanzas abiertas, pagos transfronterizos, DLT, stablecoins, tokenización y MiCA · 26 casos y fuentes oficiales verificables en cada clase",
            "<b>Blockchain Learning Path :</b> Blockchain Learning Path v0.9.0 · Programa en español: 28 módulos de cero a la infraestructura financiera programable — cripto, Bitcoin, EVM, contratos, seguridad, L2, ZK, DeFi, dinero y liquidación, stablecoins, CBDC/MDBC, pagos y FX, tokenización, RWA, mercados de capitales, custodia y regulación. 70 prácticas, 186 pruebas, apps offline",
            "<b>Universal Code Scanner :</b> Universal Code Scanner v1.1.0 — Lector Flutter de códigos QR y de barras que interpreta antes de actuar: 16 señales de riesgo locales por URL, confirmación explícita, historial e inventario cifrados con AES-256-GCM. Estado de escaneo siempre visible y tono propio de lectura. Android · iOS · macOS · PWA. Telemetría cero",
            "<b>Sandbox Labs :</b> Laboratorio de aislamiento en Linux: ejecuta código, archivos y modelos de negocio ajenos bajo políticas declaradas, y emite evidencia firmada de qué controles se aplicaron de verdad en tu equipo. 36 casos en dos familias — sandboxes técnicos y mercado de capitales con dinero simulado. Experimental y educativo, no un producto de seguridad",
            "<b>Artificial Intelligence Evolution Program :</b> AI Evolution Program v0.2.0 · 180 clases en 15 partes con materia completa · 540 notebooks con ejercicios y soluciones · PDFs por parte + programa completo (~1.100 pags) · La evolución de la IA en español: simbólica, ML, deep learning, LLMs, RAG, agentes, MLOps, seguridad y frontera",
            "<b>RootCause Web Inspector :</b> RootCause Web Inspector v0.1.0 — sensor forense de la superficie del navegador: cookies, sesiones de correo, extensiones, descargas y permisos de sitio. Panel local en 127.0.0.1, extension MV3, CERO dependencias y cero telemetria verificada en CI. Hermano de las ediciones Windows (Rust) y Mobile (Flutter)",
            "<b>Violin Adventure :</b> Mi Aventura con el Violín · App educativa para aprender violín desde los 10 años · 24 lecciones en 6 mundos, afinador cromático, metrónomo y práctica guiada · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.3.0, instaladores firmados en Releases",
            "<b>Multi Cloud Engineering Program :</b> Multi-Cloud Engineering Program v2.0.0 · 288 clases en 24 partes · 1.288 horas · El programa de ingeniería multi-cloud más completo en español: AWS, Azure, GCP, Kubernetes, Terraform, SRE, FinOps y arquitectura de sistemas · Manual PDF de 1.220 páginas, 288 labs deterministas con evidencia JSON, CLI con certificado y portal PWA.",
            "<b>Neural Network Training Labs :</b> Neural Network Training Labs v1.0 · 31 rutas (25 labs + 6 especializaciones) · 93 notebooks · Ciclo completo de ingeniería de IA con datasets públicos reales: sellado de test, registro champion/challenger, API de inferencia, ONNX/INT8/edge, DDP/FSDP2 y cadena de suministro (SBOM/SHA-256). PyTorch · Python 3.11–3.13",
            "<b>Polyglot Programming Labs :</b> El programa de programación comparada en español — 176 clases en 12 partes. Un concepto, 10 lenguajes del núcleo (Python, JS, TS, Java, C#, Go, Rust, C, SQL, PHP) verificados en CI, y un Atlas de ~40 familias. Aprende el concepto una vez y reconócelo en cualquier lenguaje",
                    "<b>Education Pedagogy Learning Sciences Program :</b> Pedagogía, Docencia y Ciencias del Aprendizaje v2.0.0 · 300 clases en 25 partes · El programa de formación pedagógica más completo en español: aprendizaje, didáctica, inclusión, currículum, evaluación, convivencia, IA educativa y liderazgo · Evidencia declarada por clase, 14 rutas por rol, 60 actividades de aula y portal offline 🇨🇱",
            "<b>Marketing Sales Growth Evolution Program :</b> Marketing, Sales & Growth Evolution Program v1.0.0 · 336 clases en 24 partes · El programa de marketing, ventas y crecimiento más completo en español: posicionamiento, pricing, venta consultiva, RevOps, growth, analítica e IA comercial · 1.344 conceptos, 1.008 métricas, 96 obras, 17 rutas por rol y portal offline 🇨🇱",
            "<b>Guitarra Adventure :</b> Mi Aventura con la Guitarra · App educativa para aprender guitarra desde los 10 años · 24 lecciones en 6 mundos, afinador de 6 cuerdas, metrónomo sin deriva y 11 notas grabadas de guitarra real · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.0.0 con instaladores en Releases",
            "<b>Agentic Plugins Toolkit :</b> agentic-plugins-toolkit · 6 plugins agénticos para Claude Code, OpenAI/Codex, Copilot, Gemini y MCP · repository-engineering · legacy-modernization · learning-program-studio · product-evolution · portfolio-governance · rootcause-response · 69 vistas generadas sin drift · Zero-deps",
            "<b>Operational AI Agents :</b> operational-ai-agents · 13 agentes para Claude Code · repository-evolution · legacy-modernization · curriculum-evolution · portfolio-publication · security-remediation · incident-root-cause · professional-profile · Contrato + gates humanos + evidencia verificable · 39 evals deterministas · Zero-deps · Cross-platform",
            "<b>Empresa Operativa Chile :</b> v1.4.0 · Crear, operar y controlar una empresa chilena a través del tiempo: constitución con evidencia, capital y CPT, patente municipal con su base legal, IVA/PPM, F29, cierre anual inmutable y auditoría. Guía, manual y glosario dentro de la app. Android, Windows y navegador. Reglas con fuente oficial. Cero telemetría. 🇨🇱",
            "<b>RootCause macOS Inspector :</b> RootCause macOS Inspector v0.1.0 — sensor forense de ciberseguridad para macOS (Rust): persistencia launchd, Gatekeeper, SIP, FileVault, XProtect, permisos TCC, procesos con firma y vecinos de red. Compara cada superficie con un estado bueno conocido y explica qué cambió, con evidencia. Telemetría: cero. Hermano de Windows, Web y Mobile",
            "<b>Codex Skills Toolkit :</b> codex-skills-toolkit · 19 Agent Skills para Codex · seguridad y supply chain · preflight y flujos funcionales · resiliencia y estado · evidencia de release · Python-first · pnpm · Cross-platform",
            "<b>RootCause QR Inspector :</b> rootcause-qr-inspector · 26 señales locales y 107 pruebas · cámara, imágenes y PDF · evidencia redactada · Flutter/Dart · local-first y telemetría cero · APK Android v0.1.4 publicado",
            "<b>Chilean School Learning Path :</b> 🇨🇱 Matemática y Lenguaje de 1° básico completos: 214 clases en 46 OA · 12.997 propuestas y 2.823 OA · fuentes MINEDUC, evaluación y dificultades de aula · Python + HTML · GitHub Pages",
            "<b>Architecture Built Environment Learning Program :</b> architecture-built-environment-learning-program · 680 clases en 68 partes y 2 fases · 12 rutas · 622 fuentes trazadas · Markdown, lector offline y GitHub Pages · Python · Español",
            "<b>PDF Reader (Windows · Android) :</b> PDF Reader v0.3.1 · lector PDF Android-first local y de solo lectura · navegación sin saltos, miniaturas acotadas e historial reabrible · Android 7+, Windows y Web · cero cuentas, permisos sensibles y telemetría · APK firmado",
            "<b>Universal Payments Engineering Lab :</b> Laboratorio autoexplicativo de ingeniería de pagos: 28 familias, DEMO local, estados, ledger, conciliación, seguridad y guías de implementación",
            "<b>Psychometrics and Assessment Program :</b> psychometrics-and-assessment-program · 5 instrumentos · 344 ítems · 81 escalas · scoring auditable · currículo: 40 clases (5 escritas) · licencias trazables · Python 3.11–3.13 · 57 tests",
            "<b>RootCause Server :</b> RootCause Server v0.2.0 — plano de control en Rust que defiende servidores y la red que los rodea: superficie expuesta, ráfagas de autenticación, acceso concedido tras la ráfaga, integridad de archivos críticos y silencio del sensor. 18 reglas con evidencia y runbook — nunca ejecuta nada. Consola local sin dependencias web",
            "<b>AWS Desktop Studio :</b> AWS Desktop Studio · 15 integraciones de inventario + 20 tutoriales · AWS CLI, Electron y localhost · Implementación en desarrollo; no acceso universal · Windows",
            "<b>AI Dataset Foundry :</b> AI Dataset Foundry v0.2.0 — factoría local-first para convertir PDF, Word, web, Git, JSON y CSV en datasets auditables para pretraining, fine-tuning, RAG y evaluación · Windows + Android offline",
            "<b>RootCause Blockchain Security :</b> Laboratorio profesional watch-only de blockchain forensics y root cause analysis para Bitcoin, Ethereum y Polygon: TX, direcciones, reconciliación, grafos, timelines e informes con evidencia verificable. CLI + API local, cero dependencias, nunca claves privadas",
            "<b>RootCause Bitcoin Defense :</b> ₿ RootCause Bitcoin Defense v0.3.0 — defensa watch-only y laboratorio forense UTXO: inputs, outputs, fees, change, procedencia, grafo de transacciones y reconciliación contable en regtest. App local, cero dependencias, nunca pide semillas ni usa fondos reales. Verificado en CI",
            "<b>Decentraland Social Arcade :</b> decentraland-social-arcade · Experiencia 3D social nativa de Decentraland · 1 MVP y arquitectura multijuego · SDK7 + ECS + TypeScript · documentación en español · sin pagos ni telemetría",
            "<b>Commerce Operating System :</b> Commerce OS v0.3.0 · demo conceptual guiada en 6 pestañas: catálogo, stock, CRM, pedidos, pagos mock y trazabilidad · Web, Windows y Android · Sin dinero ni SII real",
            "<b>Pañuelo al Viento · Cueca App :</b> Pañuelo al Viento · Academia interactiva de cueca desde los 10 años · 24 clases, Dojo con huellas y espejo, Pañuelo Lab, Escenario guiado y progreso por habilidades · Flutter local-first · Android + Windows · v0.2.0",
            "<b>QEMU/KVM Labs :</b> qemu-kvm-labs · 12 labs de virtualización real · QEMU, KVM, libvirt, cloud-init y vm-manager · Linux + WSL2",
            "<b>Database Systems Labs :</b> Programa abierto de ingeniería de bases de datos · 74 clases en 15 partes · 230 h · Del modelado conceptual a la arquitectura distribuida, la operación y la recuperación para IA · 120 fuentes con ISBN, DOI o norma citadas clase a clase y verificadas en CI · Glosario de 306 términos · El mismo caso resuelto en 27 motores",
            "<b>Video Transcript Studio :</b> Un video, una lista o un CANAL COMPLETO de YouTube → texto con marcas de tiempo. Whisper 100% local: sin API, sin cuenta, sin telemetría. Asistente de 4 etapas en escritorio Windows + panel local en 127.0.0.1 + CLI, con la misma cola. MD, PDF, TXT, SRT, VTT, JSON, MP3, OGG. FFmpeg incluido. Modo oscuro. 89 tests. 🇪🇸",
            "<b>Framework Ecosystems Labs :</b> Laboratorio de clases comparadas: el mismo contrato ejecutable, sin adaptadores, contra Express, FastAPI, Spring Boot, ASP.NET, Django, Rails, Laravel, React, Vue, Svelte y más. 149 clases en 12 partes (70 construidas, 397 casos verificados en CI) · 210 fuentes con ISBN/DOI · seguridad, datos, interfaz",
            "<b>Software Engineering Learning Suite :</b> software-engineering-learning-suite · 480 clases · 360 borradores públicos con práctica, fuentes y navegación · Python + Pages ·",
            "<b>Lifelong Learning Ecosystem :</b> Brújula curricular federada para aprender durante toda la vida · 30 recorridos reales en 6 áreas · programas, laboratorios y apps conectados con mapas visuales, evidencia verificable y un portal offline accesible",
            "<b>Modern Software Engineering Program :</b> Programa de Ingeniería de Software Moderna · 480 clases, 40 partes y 8 etapas · aprendizaje conectado, práctica, evidencia y fuentes · fundamentos → producto → arquitectura → DevOps → IA · Python + Pages ·",
            "<b>Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program :</b> Programa integral en español · 2.077 clases planificadas · 12 áreas · 133 bloques · 24 rutas profesionales · astronomía, astrofísica, ciencias espaciales e ingeniería aeroespacial · estándar pedagógico, trazabilidad y accesibilidad · licencias diferenciadas",
            "<b>Universal API Orchestrator :</b> Gateway autoalojado en FastAPI para conectar correo, mensajería y colaboración: Gmail, Outlook, WhatsApp, Telegram, Slack, Teams, Discord, Twilio y más. 13 servicios y 69 operaciones, OAuth cifrado, webhooks firmados y escrituras con aprobación e idempotencia: consultar nunca autoriza enviar",
            "<b>Applied Data Analysis and Assessment Lab :</b> Laboratorio de análisis aplicado: 14 cuadernos y 20 problemas DTPM con Pandas, Polars, R, SQL y Excel; gráficos, validación cruzada y límites explícitos",
            "<b>Learning Path Datasets :</b> Datasets multiconocimiento en JSONL con procedencia, licencia y evaluación + base vectorial local (NumPy · Qdrant) · primer pack: 1° básico chileno, 16.386 registros · Python 3.11+",
            "<b>Spherex Releases :</b> AstroTrack · SPHEREx · descargas oficiales v0.4.2 · instaladores Windows, macOS, Linux y Android + PWA para iPhone · 7 releases con sumas SHA-256 · Tauri 2 + Capacitor + GitHub Actions · datos NASA/IPAC IRSA · NASA Space Apps 2026 ·",
            "<b>Professional Recruitment Learning Path :</b> Programme ouvert en espagnol sur le recrutement : 391 cours en 32 blocs et 8 étapes ; sans relecture experte indépendante",
            "<b>ChromeOS File Explorer :</b> explorateur de fichiers de bureau pour Chromebook avec Linux (Crostini), v0.1.1, Tauri 2 + Rust ; validation sur machine physique en attente",
            "<b>RootCause ChromeOS Inspector :</b> capteur forensique local pour Chromebook (extension Manifest V3) : pression CPU, RAM et disques, 31 tests ; ce n'est pas un antivirus",
            "<b>RootCause Linux Inspector :</b> diagnostic en lecture seule de poste Linux qui déclare ce qu'il n'a pas pu inspecter, 37 tests ; version alpha v0.1.0",
],
        "project_links_title": "Liens des Projets",
        "project_link_labels": {
            "cloud_gh": "Cloud/AWS (GitHub)", "cloud_gl": "Cloud/AWS (GitLab)",
            "micro": "Microsyst\u00e8mes", "social": "Social Bot Scheduler",
            "docker": "Docker Labs", "langgraph": "LangGraph",
            "mcp": "MCP + Ollama",
            "unikernel": "Unikernel Labs",
            "chofyai": "ChofyAI Studio",
 "problem": "Problem Driven Systems Lab",
 "python": "Python Data Science Program",
            "claude": "Claude Skills Toolkit",
            "gabysql": "Gabysql",
            "rootcause": "RootCause Mobile Inspector",
            "modern": "Modern Gamedev Program",
            "machine": "Machine Operator Program",
            "rhino": "Rhino Suite",
            "human": "Human Genome Labs",
            "wsl": "Wsl Labs",
            "computational": "Computational Mathematics Program",
            "executive": "Executive Leadership Founder Program",
            "finance": "Finance and Banking Evolution Program",
            "blockchain": "Blockchain Learning Path",
            "universal": "Universal Code Scanner",
            "sandbox": "Sandbox Labs",
            "artificial": "Artificial Intelligence Evolution Program",
            "violin": "Violin Adventure",
            "multi": "Multi Cloud Engineering Program",
            "neural": "Neural Network Training Labs",
            "polyglot": "Polyglot Programming Labs",
            "education": "Education Pedagogy Learning Sciences Program",
            "marketing": "Marketing Sales Growth Evolution Program",
            "guitarra": "Guitarra Adventure",
            "agentic": "Agentic Plugins Toolkit",
            "operational": "Operational AI Agents",
            "empresa": "Empresa Operativa Chile",
            "codex": "Codex Skills Toolkit",
            "chilean": "Chilean School Learning Path",
            "architecture": "Architecture Built Environment Learning Program",
            "pdf": "PDF Reader (Windows · Android)",
            "psychometrics": "Psychometrics and Assessment Program",
            "aws": "AWS Desktop Studio",
            "ai": "AI Dataset Foundry",
            "decentraland": "Decentraland Social Arcade",
            "commerce": "Commerce Operating System",
            "panuelo": "Pañuelo al Viento · Cueca App",
            "qemu": "QEMU/KVM Labs",
            "database": "Database Systems Labs",
            "video": "Video Transcript Studio",
            "framework": "Framework Ecosystems Labs",
            "software": "Software Engineering Learning Suite",
            "lifelong": "Lifelong Learning Ecosystem",
            "astronomy": "Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program",
            "applied": "Applied Data Analysis and Assessment Lab",
            "learning": "Learning Path Datasets",
            "spherex": "Spherex Releases",
            "professional": "Professional Recruitment Learning Path",
            "chromeos": "ChromeOS File Explorer",
},
        "exp_title": "Exp\u00e9rience Pertinente",
        "exp_main_org": "Plateforme \u00e9ducative/psychom\u00e9trique (2011\u20132025)",
        "exp_main": [
            "<b>R\u00f4le :</b> D\u00e9veloppeur Senior / Architecte Logiciel (de facto)",
            "<b>Port\u00e9e :</b> Fondation \u00e9ducative ; solutions pour \u00e9coles et \u00e9quipes d\u2019orientation",
            "Conception, d\u00e9veloppement et maintenance de plateforme web d\u2019\u00e9valuation des \u00e9l\u00e8ves",
            "Migration technologique : PHP 5.4 \u2192 PHP 8.2+, migration JS pour la performance",
            "Modules de rapports avanc\u00e9s : PDF, graphiques, Excel avec indicateurs psychom\u00e9triques",
            "Importation/migration de donn\u00e9es depuis Excel avec validations",
            "Automatisation des communications : envoi massif (SMTP, Constant Contact), segmentation",
            "Support de haut niveau aux utilisateurs",
            "<b>Sécurité :</b> analyse forensique d'attaques du serveur, revue des journaux Apache/PHP pour détecter une activité anormale d'IP inconnues, tests OWASP ZAP et tests de charge JMeter",
            "<b>Technologies :</b> PHP 5/8, JavaScript, jQuery, HTML, CSS, SQL Server, MySQL, Apache, Linux, LimeSurvey, JMeter, OWASP ZAP",
        ],
        "exp_prev_title": "Exp\u00e9rience Pr\u00e9c\u00e9dente",
        "exp_prev": [
            "<b>Gouvernement (CONACE) :</b> Syst\u00e8mes RH, approvisionnement, inventaires, rapports PDF/Excel, modules de s\u00e9curit\u00e9",
            "<b>Financier/Paiements (Transbank, PointPay, Corpvida) :</b> Syst\u00e8mes GSET, facturation, SQL Server/Oracle, VB6 COM, Crystal Reports",
            "<b>D\u00e9veloppement web pour diverses organisations (Giro Ingenier\u00eda, h\u00f4tels, \u00e9coles) :</b> Sites dynamiques/statiques, intranets, enqu\u00eates, environnements \u00e9ducatifs",
        ],
        "edu_title": "\u00c9ducation",
        "edu": [
            "Ing\u00e9nierie Informatique, Universidad de Tarapac\u00e1, Arica",
            "Technicien en Administration des Entreprises (Marketing), INACAP (Certification SAP User)",
            "Divers cours : J2EE, web mobile, cybers\u00e9curit\u00e9",
        ],
        "tech_title": "Comp\u00e9tences Techniques",
        "tech_header": ["Cat\u00e9gorie", "Technologies / Outils"],
        "tech_rows": [
            ["Backend", "PHP (4/5/8.x), JavaScript/Node.js, TypeScript, Python (FastAPI), Go, Rust, C#, Ruby"],
            ["Frontend", "HTML, CSS, JavaScript"],
            ["Bases de Donn\u00e9es", "SQL Server, MySQL/MariaDB, PostgreSQL, MongoDB, Redis, SQLite, DuckDB"],
            ["Serveurs/Environnements", "Docker, Kubernetes, Linux, Windows Server, Apache"],
            ["Cloud/Infrastructure", "Terraform, AWS (S3, Amplify, CloudFront), OIDC, FinOps/Budgets, CI/CD (GitHub Actions/GitLab CI)"],
            ["Observabilit\u00e9", "Prometheus, Grafana"],
            ["Qualit\u00e9/S\u00e9curit\u00e9", "Hardening, secret scanning (Gitleaks, TruffleHog), anti-injection, Trivy, pip-audit"],
            ["R\u00e9silience", "Circuit breakers, Idempotency"],
            ["IA/Automatisation", "LangGraph, MCP (Model Context Protocol), Ollama, n8n"],
            ["DX", "Hub CLI, doctor/smoke tests"],
        ],
        "style_title": "Style de Travail",
        "style": [
            "Orient\u00e9 solutions et d\u00e9tails",
            "Responsable et engag\u00e9",
            "Bonne communication avec les \u00e9quipes non techniques",
            "Apprentissage continu",
        ],
        "obj_title": "Objectif Actuel",
        "obj": "Int\u00e9grer une \u00e9quipe o\u00f9 je puisse apporter mon exp\u00e9rience en modernisation de syst\u00e8mes, d\u00e9veloppement full-stack et gestion de plateformes, en contribuant \u00e0 des projets \u00e0 fort impact ax\u00e9s sur la qualit\u00e9, la r\u00e9silience et l\u2019am\u00e9lioration continue.",
        "ref_title": "R\u00e9f\u00e9rences Professionnelles",
        "ref_name": "Jean Claude Dupry",
        "ref_role": "Ancien responsable direct",
        "ref_mobile": "T\u00e9l\u00e9phone : +56 9 9415 6984",
        "footer": "Portfolio Professionnel \u2014 Page",
    }

    # ──────────────────── CHINESE (Simplified) ───────
    T["zh"] = {
        "subtitle": "解决方案架构师 | 高级全栈开发 | 现代化、自动化与应用AI",
        "contact_labels": {
            "email": "\u7535\u5b50\u90ae\u4ef6", "linkedin": "LinkedIn", "web": "\u4f5c\u54c1\u96c6\u7f51\u7ad9",
            "github": "GitHub", "gitlab": "GitLab", "country": "\u56fd\u5bb6",
        },
        "intro_title": "\u4e13\u4e1a\u4ecb\u7ecd",
        "intro": [
            "\u8ba1\u7b97\u673a\u79d1\u5b66\u5de5\u7a0b\u4e13\u4e1a\u6bd5\u4e1a\uff0c\u62e5\u6709\u8d85\u8fc716\u5e74\u4e3a\u516c\u5171\u548c\u79c1\u8425\u7ec4\u7ec7\u5f00\u53d1\u3001\u7ef4\u62a4\u548c\u73b0\u4ee3\u5316Web\u89e3\u51b3\u65b9\u6848\u7684\u7ecf\u9a8c\u3002\u4e13\u6ce8\u4e8e\u5173\u952e\u4efb\u52a1\u7cfb\u7edf\u3001\u590d\u6742\u5e73\u53f0\u3001\u8fd0\u8425\u8fde\u7eed\u6027\u3001\u6570\u636e\u8d28\u91cf\u548c\u6027\u80fd\u3002",
            "\u8fc7\u53bb14\u5e74\u4e13\u6ce8\u4e8e\u6559\u80b2/\u5fc3\u7406\u6d4b\u91cf\u5e73\u53f0\u7684\u8bbe\u8ba1\u3001\u5f00\u53d1\u548c\u6f14\u8fdb\u3002\u7ed3\u5408\u540e\u7aef\u3001\u524d\u7aef\u3001\u6570\u636e\u5e93\u3001\u9ad8\u7ea7\u62a5\u544a\uff0c\u4ee5\u53ca\u6700\u8fd1\u7684\u81ea\u52a8\u5316\u548c\u667a\u80fdAI\uff0c\u4e13\u6ce8\u4e8e\u97e7\u6027\u548c\u53ef\u89c2\u6d4b\u6027\u3002",
            "\u4e13\u4e1a\u6807\u5fd7\uff1a\u6e10\u8fdb\u5f0f\u73b0\u4ee3\u5316\u2014\u2014\u63a5\u7ba1\u590d\u6742\u7684\u9057\u7559\u7cfb\u7edf\uff0c\u6df1\u5165\u7406\u89e3\u5b83\u4eec\uff0c\u5e76\u5229\u7528\u9ad8\u7ea7\u53ef\u89c2\u6d4b\u6027\u3001\u5de5\u4e1a\u7ea7\u97e7\u6027\u3001\u4e91\u539f\u751f\u67b6\u6784\uff08DevOps/FinOps\uff09\u5c06\u5176\u6f14\u8fdb\u5230\u73b0\u4ee3\u3001\u7a33\u5b9a\u3001\u53ef\u6269\u5c55\u7684\u72b6\u6001\uff0c\u59cb\u7ec8\u786e\u4fdd\u8fd0\u8425\u8fde\u7eed\u6027\u3002",
        ],
        "vp_title": "\u4ef7\u503c\u4e3b\u5f20",
        "vp": [
            "遗留系统现代化（PHP 5.x → PHP 8.x，解耦架构）",
            "复杂Web平台的设计/维护（多模块、大数据量、与银行/支付/政府的集成）",
            "优化、可观测性、可扩展性（SQL调优、Prometheus/Grafana仪表板）",
            "自动化、分析、AI（PDF/Excel报告、指标、智能AI原型）",
            "云和治理/FinOps（Terraform、OIDC、AWS Budgets）",
            "开发者体验/DX（Docker Labs、Hub CLI、doctor/smoke tests）",
            "全局业务视角（营销、管理、财务研究）",
        ],
        "projects_title": "\u5f53\u524d\u9879\u76ee\u548c\u5173\u6ce8\u70b9\uff08\u516c\u5f00\u4f5c\u54c1\u96c6\uff09",
        "projects_intro": "\u5c55\u793a\u5f53\u524d\u80fd\u529b\u7684\u516c\u5f00\u4ed3\u5e93\uff1a",
        "projects": [
            "<b>弹性架构和不可变基础设施：</b>CI/CD与GitHub Actions/OIDC、Terraform、FinOps/AWS Budgets",
            "<b>可观测性和DX：</b>Docker Labs与Prometheus/Grafana、DevTools Learning Suite（Hub CLI）、doctor/smoke tests",
            "<b>智能AI：</b>LangGraph + Ollama（本地AI），25个演示，每案例Docker，CI/CD，有状态智能体",
            "<b>Social Bot Scheduler：</b>9轴集成矩阵、9个数据库引擎、n8n编排、Prometheus/Grafana",
            "<b>MCP + Ollama本地：</b>本地AI聊天、MCP工具、100%私密",
            "<b>Unikernel Labs：</b>Windows控制中心 — WSL2 + Node.js + WinForms，Unikraft服务",
            "<b>ChofyAI Studio：</b>macOS本地AI启动器 — Tauri + Rust + React，Apple Silicon",
            "<b>Problem Driven Systems Lab：</b> Laboratorio Docker-first con 12 problemas reales de ingeniería resueltos en 7 stacks (PHP · Python · Node.js · Java · .NET · Go · Rust): rendimiento, observabilidad, resiliencia, modernización legacy y arquitectura — con evidencia operacional verificable",
            "<b>Claude Skills Toolkit：</b> claude-skills-toolkit · 14 skills agentic para Claude Code · security-audit (12 capas: OSV/KEV/EPSS/SAST/…) · python-lint-guard (paridad local↔CI) · python-deps-pinning · version-bump · md-to-doc · yaml-control · md-lint-fix · docker-cleanup · Zero-deps por defecto · Cross-platform",
            "<b>Gabysql：</b> GabySQL · Base de datos embebida en Rust, multiplataforma, archivo único .db, WAL, API HTTP/JSON y admin web liviano. Diseñada para entornos embebidos y edge",
            "<b>Python Data Science Program：</b> Python Data Science Program v3.11.0 · 232 clases en 9 partes (100%) · App Windows Qt nativa (PySide6) con la clase en HTML + APK Android con las 232 clases embebidas + lab Python (Flask+Jupyter real) · Currículo Python/Polars, ML+Optuna/SHAP, DL (PyTorch/LLMs/LoRA-DPO/MCP/agentes/multimodal/JAX), estadística+causalidad, MLOps, ética, capstones",
            "<b>Automa · PC Orchestrator v0.2.0：</b> Orquestador local de acciones efectivas sobre Windows · 20 flows declarativos JSON que abren ventanas reales, interactúan con DOM, capturan evidencia · Panel local 127.0.0.1 (pywebview + PyInstaller) · Python 3.10+, Playwright (headless/visible), SQLite historial, OCR/visión, uv packaging, 115 pytest tests, instalador Windows firmado · Local-first",
            "<b>RootCause · Windows Inspector v0.11.0：</b> Diagnóstico forense para Windows 10/11 escrito en Rust (edition 2024) · Descubre qué proceso, servicio, carpeta, conexión o traza ETL degrada el equipo · 5 ediciones publicadas: GUI Setup.exe, Portable .zip, CLI single-binary rootcause.exe, módulo PowerShell .psm1, extensión VS Code .vsix · ETW · WPR · SHA256SUMS por release · Diagnóstico primero, intervención después",
            "<b>RootCause Mobile Inspector：</b> RootCause Mobile v0.8.0 — sensor forense de diagnóstico para Android e iOS (Flutter). Compara cada app consigo misma para detectar consumo anómalo, señala stalkerware activo y distingue permisos concedidos de los solo pedidos. Evidencia PDF, 5 idiomas. Sin permiso INTERNET: telemetría cero, verificada en cada build",
            "<b>Modern Gamedev Program：</b> El programa de desarrollo de videojuegos más completo en español — 352 clases en 22 partes, de fundamentos a nivel profesional. 2D/3D, física, shaders, IA, audio, multijugador, VR/AR, optimización y producción; más especialización en ingeniería: sistemas de gameplay, backend, IA generativa y motores. Godot · Unity · Unreal",
            "<b>Modern Cybersecurity Program：</b> El programa de ciberseguridad más completo en español — 340 clases, 19 partes, de fundamentos a nivel experto. Laboratorios Docker, retos CTF, autoevaluaciones, guías PDF/PPTX y mapeo a 7 certificaciones (Security+, PenTest+, CySA+, OSCP, CISSP, BTL1, SANS) con 86–92% de cobertura",
            "<b>Machine Operator Program：</b> Base documental del Programa de Operación y Simulación de Máquinas — mandos, instrumentos, historia, reglamentos y diseño de simulación de motos, autos, buses, grúas, buques, aeronaves y naves espaciales, con foco educativo y de seguridad",
            "<b>Rhino Suite：</b> Rhino Suite · Suite ofimática web y de escritorio construida desde cero — editor de documentos con modelo estructurado, motores Rust/WASM + motor TypeScript compatible, API Go, intercambio DOCX/ODT y monorepo evolutivo por fases",
            "<b>Human Genome Labs：</b> Human Genome Labs v1.0 · Plataforma científica evolutiva y reproducible para genética molecular y genómica · Núcleo TypeScript: secuencias, traducción, ORF, variantes y G-cuádruplex · Contratos ScientificResult · FASTA/GFF3/VCF · Módulos con madurez y evidencia explícitas · CLI + lab web PWA + juego",
            "<b>Wsl Labs：</b> WSL Container Center · Levanta y controla contenedores en Windows con wslc, el motor de contenedores nativo de WSL — 12 casos reales portados de docker-labs, panel de control + launcher. Sin Docker Desktop",
            "<b>Computational Mathematics Program：</b> Matemática computacional en español · 18 partes · 360 clases en 5 etapas: de contar con los dedos a reproducir un paper · 360 demostraciones deterministas verificadas en CI · sin dependencias para aprender · 1080 notebooks · 489 términos de glosario · manual completo en PDF",
            "<b>Modern Business Creation Program：</b> Programa de 24 partes y 336 clases para crear y operar una empresa real en Chile: de la idea a la constitución, el SII, la operación, la crisis y la salida. Con 360 diagramas, glosario de 1.251 términos y manual de 1.541 páginas en PDF",
            "<b>Executive Leadership Founder Program：</b> Programa ejecutivo abierto de 288 clases en 24 partes · 720 h · De asumir tu primer resultado a dirigir una empresa y crear la tuya: liderazgo, equipos, talento, operaciones, KPI/OKR, finanzas, ventas, marketing, producto, estrategia, riesgo, IA, directorio, M&A y founder track Chile · 24 casos, 96 labs y 39 plantillas",
            "<b>Finance and Banking Evolution Program：</b> Programa abierto de 356 clases en 23 partes · 534 h · De calcular un porcentaje a construir y defender un banco digital: matemática financiera, contabilidad NIIF, crédito, riesgos, Basilea III, cumplimiento, finanzas abiertas, pagos transfronterizos, DLT, stablecoins, tokenización y MiCA · 26 casos y fuentes oficiales verificables en cada clase",
            "<b>Blockchain Learning Path：</b> Blockchain Learning Path v0.9.0 · Programa en español: 28 módulos de cero a la infraestructura financiera programable — cripto, Bitcoin, EVM, contratos, seguridad, L2, ZK, DeFi, dinero y liquidación, stablecoins, CBDC/MDBC, pagos y FX, tokenización, RWA, mercados de capitales, custodia y regulación. 70 prácticas, 186 pruebas, apps offline",
            "<b>Universal Code Scanner：</b> Universal Code Scanner v1.1.0 — Lector Flutter de códigos QR y de barras que interpreta antes de actuar: 16 señales de riesgo locales por URL, confirmación explícita, historial e inventario cifrados con AES-256-GCM. Estado de escaneo siempre visible y tono propio de lectura. Android · iOS · macOS · PWA. Telemetría cero",
            "<b>Sandbox Labs：</b> Laboratorio de aislamiento en Linux: ejecuta código, archivos y modelos de negocio ajenos bajo políticas declaradas, y emite evidencia firmada de qué controles se aplicaron de verdad en tu equipo. 36 casos en dos familias — sandboxes técnicos y mercado de capitales con dinero simulado. Experimental y educativo, no un producto de seguridad",
            "<b>Artificial Intelligence Evolution Program：</b> AI Evolution Program v0.2.0 · 180 clases en 15 partes con materia completa · 540 notebooks con ejercicios y soluciones · PDFs por parte + programa completo (~1.100 pags) · La evolución de la IA en español: simbólica, ML, deep learning, LLMs, RAG, agentes, MLOps, seguridad y frontera",
            "<b>RootCause Web Inspector：</b> RootCause Web Inspector v0.1.0 — sensor forense de la superficie del navegador: cookies, sesiones de correo, extensiones, descargas y permisos de sitio. Panel local en 127.0.0.1, extension MV3, CERO dependencias y cero telemetria verificada en CI. Hermano de las ediciones Windows (Rust) y Mobile (Flutter)",
            "<b>Violin Adventure：</b> Mi Aventura con el Violín · App educativa para aprender violín desde los 10 años · 24 lecciones en 6 mundos, afinador cromático, metrónomo y práctica guiada · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.3.0, instaladores firmados en Releases",
            "<b>Multi Cloud Engineering Program：</b> Multi-Cloud Engineering Program v2.0.0 · 288 clases en 24 partes · 1.288 horas · El programa de ingeniería multi-cloud más completo en español: AWS, Azure, GCP, Kubernetes, Terraform, SRE, FinOps y arquitectura de sistemas · Manual PDF de 1.220 páginas, 288 labs deterministas con evidencia JSON, CLI con certificado y portal PWA.",
            "<b>Neural Network Training Labs：</b> Neural Network Training Labs v1.0 · 31 rutas (25 labs + 6 especializaciones) · 93 notebooks · Ciclo completo de ingeniería de IA con datasets públicos reales: sellado de test, registro champion/challenger, API de inferencia, ONNX/INT8/edge, DDP/FSDP2 y cadena de suministro (SBOM/SHA-256). PyTorch · Python 3.11–3.13",
            "<b>Polyglot Programming Labs：</b> El programa de programación comparada en español — 176 clases en 12 partes. Un concepto, 10 lenguajes del núcleo (Python, JS, TS, Java, C#, Go, Rust, C, SQL, PHP) verificados en CI, y un Atlas de ~40 familias. Aprende el concepto una vez y reconócelo en cualquier lenguaje",
                    "<b>Education Pedagogy Learning Sciences Program：</b> Pedagogía, Docencia y Ciencias del Aprendizaje v2.0.0 · 300 clases en 25 partes · El programa de formación pedagógica más completo en español: aprendizaje, didáctica, inclusión, currículum, evaluación, convivencia, IA educativa y liderazgo · Evidencia declarada por clase, 14 rutas por rol, 60 actividades de aula y portal offline 🇨🇱",
            "<b>Marketing Sales Growth Evolution Program：</b> Marketing, Sales & Growth Evolution Program v1.0.0 · 336 clases en 24 partes · El programa de marketing, ventas y crecimiento más completo en español: posicionamiento, pricing, venta consultiva, RevOps, growth, analítica e IA comercial · 1.344 conceptos, 1.008 métricas, 96 obras, 17 rutas por rol y portal offline 🇨🇱",
            "<b>Guitarra Adventure：</b> Mi Aventura con la Guitarra · App educativa para aprender guitarra desde los 10 años · 24 lecciones en 6 mundos, afinador de 6 cuerdas, metrónomo sin deriva y 11 notas grabadas de guitarra real · Tauri 2 + React + TypeScript · Windows, Android, Linux, macOS, iOS y PWA · Sin publicidad, sin cuentas, offline · v1.0.0 con instaladores en Releases",
            "<b>Agentic Plugins Toolkit：</b> agentic-plugins-toolkit · 6 plugins agénticos para Claude Code, OpenAI/Codex, Copilot, Gemini y MCP · repository-engineering · legacy-modernization · learning-program-studio · product-evolution · portfolio-governance · rootcause-response · 69 vistas generadas sin drift · Zero-deps",
            "<b>Operational AI Agents：</b> operational-ai-agents · 13 agentes para Claude Code · repository-evolution · legacy-modernization · curriculum-evolution · portfolio-publication · security-remediation · incident-root-cause · professional-profile · Contrato + gates humanos + evidencia verificable · 39 evals deterministas · Zero-deps · Cross-platform",
            "<b>Empresa Operativa Chile：</b> v1.4.0 · Crear, operar y controlar una empresa chilena a través del tiempo: constitución con evidencia, capital y CPT, patente municipal con su base legal, IVA/PPM, F29, cierre anual inmutable y auditoría. Guía, manual y glosario dentro de la app. Android, Windows y navegador. Reglas con fuente oficial. Cero telemetría. 🇨🇱",
            "<b>RootCause macOS Inspector：</b> RootCause macOS Inspector v0.1.0 — sensor forense de ciberseguridad para macOS (Rust): persistencia launchd, Gatekeeper, SIP, FileVault, XProtect, permisos TCC, procesos con firma y vecinos de red. Compara cada superficie con un estado bueno conocido y explica qué cambió, con evidencia. Telemetría: cero. Hermano de Windows, Web y Mobile",
            "<b>Codex Skills Toolkit：</b> codex-skills-toolkit · 19 Agent Skills para Codex · seguridad y supply chain · preflight y flujos funcionales · resiliencia y estado · evidencia de release · Python-first · pnpm · Cross-platform",
            "<b>RootCause QR Inspector：</b> rootcause-qr-inspector · 26 señales locales y 107 pruebas · cámara, imágenes y PDF · evidencia redactada · Flutter/Dart · local-first y telemetría cero · APK Android v0.1.4 publicado",
            "<b>Chilean School Learning Path：</b> 🇨🇱 Matemática y Lenguaje de 1° básico completos: 214 clases en 46 OA · 12.997 propuestas y 2.823 OA · fuentes MINEDUC, evaluación y dificultades de aula · Python + HTML · GitHub Pages",
            "<b>Architecture Built Environment Learning Program：</b> architecture-built-environment-learning-program · 680 clases en 68 partes y 2 fases · 12 rutas · 622 fuentes trazadas · Markdown, lector offline y GitHub Pages · Python · Español",
            "<b>PDF Reader (Windows · Android)：</b> PDF Reader v0.3.1 · lector PDF Android-first local y de solo lectura · navegación sin saltos, miniaturas acotadas e historial reabrible · Android 7+, Windows y Web · cero cuentas, permisos sensibles y telemetría · APK firmado",
            "<b>Universal Payments Engineering Lab：</b> Laboratorio autoexplicativo de ingeniería de pagos: 28 familias, DEMO local, estados, ledger, conciliación, seguridad y guías de implementación",
            "<b>Psychometrics and Assessment Program：</b> psychometrics-and-assessment-program · 5 instrumentos · 344 ítems · 81 escalas · scoring auditable · currículo: 40 clases (5 escritas) · licencias trazables · Python 3.11–3.13 · 57 tests",
            "<b>RootCause Server：</b> RootCause Server v0.2.0 — plano de control en Rust que defiende servidores y la red que los rodea: superficie expuesta, ráfagas de autenticación, acceso concedido tras la ráfaga, integridad de archivos críticos y silencio del sensor. 18 reglas con evidencia y runbook — nunca ejecuta nada. Consola local sin dependencias web",
            "<b>AWS Desktop Studio：</b> AWS Desktop Studio · 15 integraciones de inventario + 20 tutoriales · AWS CLI, Electron y localhost · Implementación en desarrollo; no acceso universal · Windows",
            "<b>AI Dataset Foundry：</b> AI Dataset Foundry v0.2.0 — factoría local-first para convertir PDF, Word, web, Git, JSON y CSV en datasets auditables para pretraining, fine-tuning, RAG y evaluación · Windows + Android offline",
            "<b>RootCause Blockchain Security：</b> Laboratorio profesional watch-only de blockchain forensics y root cause analysis para Bitcoin, Ethereum y Polygon: TX, direcciones, reconciliación, grafos, timelines e informes con evidencia verificable. CLI + API local, cero dependencias, nunca claves privadas",
            "<b>RootCause Bitcoin Defense：</b> ₿ RootCause Bitcoin Defense v0.3.0 — defensa watch-only y laboratorio forense UTXO: inputs, outputs, fees, change, procedencia, grafo de transacciones y reconciliación contable en regtest. App local, cero dependencias, nunca pide semillas ni usa fondos reales. Verificado en CI",
            "<b>Decentraland Social Arcade：</b> decentraland-social-arcade · Experiencia 3D social nativa de Decentraland · 1 MVP y arquitectura multijuego · SDK7 + ECS + TypeScript · documentación en español · sin pagos ni telemetría",
            "<b>Commerce Operating System：</b> Commerce OS v0.3.0 · demo conceptual guiada en 6 pestañas: catálogo, stock, CRM, pedidos, pagos mock y trazabilidad · Web, Windows y Android · Sin dinero ni SII real",
            "<b>Pañuelo al Viento · Cueca App：</b> Pañuelo al Viento · Academia interactiva de cueca desde los 10 años · 24 clases, Dojo con huellas y espejo, Pañuelo Lab, Escenario guiado y progreso por habilidades · Flutter local-first · Android + Windows · v0.2.0",
            "<b>QEMU/KVM Labs：</b> qemu-kvm-labs · 12 labs de virtualización real · QEMU, KVM, libvirt, cloud-init y vm-manager · Linux + WSL2",
            "<b>Database Systems Labs：</b> Programa abierto de ingeniería de bases de datos · 74 clases en 15 partes · 230 h · Del modelado conceptual a la arquitectura distribuida, la operación y la recuperación para IA · 120 fuentes con ISBN, DOI o norma citadas clase a clase y verificadas en CI · Glosario de 306 términos · El mismo caso resuelto en 27 motores",
            "<b>Video Transcript Studio：</b> Un video, una lista o un CANAL COMPLETO de YouTube → texto con marcas de tiempo. Whisper 100% local: sin API, sin cuenta, sin telemetría. Asistente de 4 etapas en escritorio Windows + panel local en 127.0.0.1 + CLI, con la misma cola. MD, PDF, TXT, SRT, VTT, JSON, MP3, OGG. FFmpeg incluido. Modo oscuro. 89 tests. 🇪🇸",
            "<b>Framework Ecosystems Labs：</b> Laboratorio de clases comparadas: el mismo contrato ejecutable, sin adaptadores, contra Express, FastAPI, Spring Boot, ASP.NET, Django, Rails, Laravel, React, Vue, Svelte y más. 149 clases en 12 partes (70 construidas, 397 casos verificados en CI) · 210 fuentes con ISBN/DOI · seguridad, datos, interfaz",
            "<b>Software Engineering Learning Suite：</b> software-engineering-learning-suite · 480 clases · 360 borradores públicos con práctica, fuentes y navegación · Python + Pages ·",
            "<b>Lifelong Learning Ecosystem：</b> Brújula curricular federada para aprender durante toda la vida · 30 recorridos reales en 6 áreas · programas, laboratorios y apps conectados con mapas visuales, evidencia verificable y un portal offline accesible",
            "<b>Modern Software Engineering Program：</b> Programa de Ingeniería de Software Moderna · 480 clases, 40 partes y 8 etapas · aprendizaje conectado, práctica, evidencia y fuentes · fundamentos → producto → arquitectura → DevOps → IA · Python + Pages ·",
            "<b>Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program：</b> Programa integral en español · 2.077 clases planificadas · 12 áreas · 133 bloques · 24 rutas profesionales · astronomía, astrofísica, ciencias espaciales e ingeniería aeroespacial · estándar pedagógico, trazabilidad y accesibilidad · licencias diferenciadas",
            "<b>Universal API Orchestrator：</b> Gateway autoalojado en FastAPI para conectar correo, mensajería y colaboración: Gmail, Outlook, WhatsApp, Telegram, Slack, Teams, Discord, Twilio y más. 13 servicios y 69 operaciones, OAuth cifrado, webhooks firmados y escrituras con aprobación e idempotencia: consultar nunca autoriza enviar",
            "<b>Applied Data Analysis and Assessment Lab：</b> Laboratorio de análisis aplicado: 14 cuadernos y 20 problemas DTPM con Pandas, Polars, R, SQL y Excel; gráficos, validación cruzada y límites explícitos",
            "<b>Learning Path Datasets：</b> Datasets multiconocimiento en JSONL con procedencia, licencia y evaluación + base vectorial local (NumPy · Qdrant) · primer pack: 1° básico chileno, 16.386 registros · Python 3.11+",
            "<b>Spherex Releases：</b> AstroTrack · SPHEREx · descargas oficiales v0.4.2 · instaladores Windows, macOS, Linux y Android + PWA para iPhone · 7 releases con sumas SHA-256 · Tauri 2 + Capacitor + GitHub Actions · datos NASA/IPAC IRSA · NASA Space Apps 2026 ·",
            "<b>Professional Recruitment Learning Path：</b> 西班牙语人员甄选开放课程：8 个阶段、32 个模块、391 节课；尚未经过独立专家评审",
            "<b>ChromeOS File Explorer：</b> 面向启用 Linux（Crostini）的 Chromebook 的桌面文件管理器，v0.1.1，Tauri 2 + Rust；尚未在实体设备上验证",
            "<b>RootCause ChromeOS Inspector：</b> Chromebook 本地取证传感器（Manifest V3 扩展）：CPU、内存与磁盘压力，31 项测试；并非杀毒软件",
            "<b>RootCause Linux Inspector：</b> 只读的 Linux 工作站诊断工具，会声明未能检查的部分，37 项测试；alpha 版 v0.1.0",
],
        "project_links_title": "\u9879\u76ee\u94fe\u63a5",
        "project_link_labels": {
            "cloud_gh": "Cloud/AWS (GitHub)", "cloud_gl": "Cloud/AWS (GitLab)",
            "micro": "Web \u5de5\u5177", "social": "Social Bot Scheduler",
            "docker": "Docker Labs", "langgraph": "LangGraph",
            "mcp": "MCP + Ollama",
            "unikernel": "Unikernel Labs",
            "chofyai": "ChofyAI Studio",
 "problem": "Problem Driven Systems Lab",
 "python": "Python Data Science Program",
            "claude": "Claude Skills Toolkit",
            "gabysql": "Gabysql",
            "rootcause": "RootCause Mobile Inspector",
            "modern": "Modern Gamedev Program",
            "machine": "Machine Operator Program",
            "rhino": "Rhino Suite",
            "human": "Human Genome Labs",
            "wsl": "Wsl Labs",
            "computational": "Computational Mathematics Program",
            "executive": "Executive Leadership Founder Program",
            "finance": "Finance and Banking Evolution Program",
            "blockchain": "Blockchain Learning Path",
            "universal": "Universal Code Scanner",
            "sandbox": "Sandbox Labs",
            "artificial": "Artificial Intelligence Evolution Program",
            "violin": "Violin Adventure",
            "multi": "Multi Cloud Engineering Program",
            "neural": "Neural Network Training Labs",
            "polyglot": "Polyglot Programming Labs",
            "education": "Education Pedagogy Learning Sciences Program",
            "marketing": "Marketing Sales Growth Evolution Program",
            "guitarra": "Guitarra Adventure",
            "agentic": "Agentic Plugins Toolkit",
            "operational": "Operational AI Agents",
            "empresa": "Empresa Operativa Chile",
            "codex": "Codex Skills Toolkit",
            "chilean": "Chilean School Learning Path",
            "architecture": "Architecture Built Environment Learning Program",
            "pdf": "PDF Reader (Windows · Android)",
            "psychometrics": "Psychometrics and Assessment Program",
            "aws": "AWS Desktop Studio",
            "ai": "AI Dataset Foundry",
            "decentraland": "Decentraland Social Arcade",
            "commerce": "Commerce Operating System",
            "panuelo": "Pañuelo al Viento · Cueca App",
            "qemu": "QEMU/KVM Labs",
            "database": "Database Systems Labs",
            "video": "Video Transcript Studio",
            "framework": "Framework Ecosystems Labs",
            "software": "Software Engineering Learning Suite",
            "lifelong": "Lifelong Learning Ecosystem",
            "astronomy": "Astronomy Astrophysics Space Sciences Aerospace Engineering Learning Program",
            "applied": "Applied Data Analysis and Assessment Lab",
            "learning": "Learning Path Datasets",
            "spherex": "Spherex Releases",
            "professional": "Professional Recruitment Learning Path",
            "chromeos": "ChromeOS File Explorer",
},
        "exp_title": "\u76f8\u5173\u7ecf\u9a8c",
        "exp_main_org": "\u6559\u80b2/\u5fc3\u7406\u6d4b\u91cf\u5e73\u53f0 (2011\u20132025)",
        "exp_main": [
            "<b>\u89d2\u8272\uff1a</b>\u9ad8\u7ea7\u5f00\u53d1\u4eba\u5458 / \u8f6f\u4ef6\u67b6\u6784\u5e08\uff08\u5b9e\u9645\uff09",
            "<b>\u8303\u56f4\uff1a</b>\u6559\u80b2\u57fa\u91d1\u4f1a\uff1b\u4e3a\u5b66\u6821\u548c\u6307\u5bfc\u56e2\u961f\u63d0\u4f9b\u89e3\u51b3\u65b9\u6848",
            "\u8bbe\u8ba1\u3001\u5f00\u53d1\u548c\u7ef4\u62a4\u5b66\u751f\u8bc4\u4f30Web\u5e73\u53f0",
            "\u6280\u672f\u8fc1\u79fb\uff1aPHP 5.4 \u2192 PHP 8.2+\uff0cJS\u8fc1\u79fb\u4ee5\u63d0\u9ad8\u6027\u80fd",
            "\u9ad8\u7ea7\u62a5\u544a\u6a21\u5757\uff1aPDF\u3001\u56fe\u8868\u3001\u5e26\u5fc3\u7406\u6d4b\u91cf\u6307\u6807\u7684Excel",
            "\u4eceExcel\u5bfc\u5165/\u8fc1\u79fb\u6570\u636e\u5e76\u8fdb\u884c\u9a8c\u8bc1",
            "\u901a\u4fe1\u81ea\u52a8\u5316\uff1a\u5927\u89c4\u6a21\u90ae\u4ef6\uff08SMTP\u3001Constant Contact\uff09\u3001\u7ec6\u5206",
            "\u9ad8\u7ea7\u7528\u6237\u652f\u6301",
            "<b>\u5b89\u5168\uff1a</b>\u670d\u52a1\u5668\u653b\u51fb\u53d6\u8bc1\u5206\u6790\u3001\u5ba1\u67e5Apache/PHP\u65e5\u5fd7\u4ee5\u68c0\u6d4b\u672a\u77e5IP\u7684\u5f02\u5e38\u6d3b\u52a8\u3001OWASP ZAP\u5b89\u5168\u6d4b\u8bd5\u4e0eJMeter\u8d1f\u8f7d\u6d4b\u8bd5",
            "<b>\u6280\u672f\uff1a</b>PHP 5/8\u3001JavaScript\u3001jQuery\u3001HTML\u3001CSS\u3001SQL Server\u3001MySQL\u3001Apache\u3001Linux\u3001LimeSurvey\u3001JMeter\u3001OWASP ZAP",
        ],
        "exp_prev_title": "\u4ee5\u5f80\u7ecf\u9a8c",
        "exp_prev": [
            "<b>\u653f\u5e9c (CONACE)\uff1a</b>\u4eba\u529b\u8d44\u6e90\u7cfb\u7edf\u3001\u91c7\u8d2d\u3001\u5e93\u5b58\u3001PDF/Excel\u62a5\u544a\u3001\u5b89\u5168\u6a21\u5757",
            "<b>\u91d1\u878d/\u652f\u4ed8 (Transbank, PointPay, Corpvida)\uff1a</b>GSET\u7cfb\u7edf\u3001\u8ba1\u8d39\u3001SQL Server/Oracle\u3001VB6 COM\u3001Crystal Reports",
            "<b>\u4e3a\u5404\u79cd\u7ec4\u7ec7\u8fdb\u884cWeb\u5f00\u53d1 (Giro Ingenier\u00eda, \u9152\u5e97, \u5b66\u6821)\uff1a</b>\u52a8\u6001/\u9759\u6001\u7f51\u7ad9\u3001\u5185\u8054\u7f51\u3001\u8c03\u67e5\u3001\u6559\u80b2\u73af\u5883",
        ],
        "edu_title": "\u6559\u80b2\u80cc\u666f",
        "edu": [
            "\u8ba1\u7b97\u673a\u79d1\u5b66\u5de5\u7a0b\uff0cUniversidad de Tarapac\u00e1\uff0cArica",
            "\u4f01\u4e1a\u7ba1\u7406\u6280\u672f\u5458\uff08\u8425\u9500\uff09\uff0cINACAP\uff08SAP\u7528\u6237\u8ba4\u8bc1\uff09",
            "\u5404\u79cd\u8bfe\u7a0b\uff1aJ2EE\u3001\u79fb\u52a8Web\u3001\u7f51\u7edc\u5b89\u5168",
        ],
        "tech_title": "\u6280\u672f\u80fd\u529b",
        "tech_header": ["\u7c7b\u522b", "\u6280\u672f / \u5de5\u5177"],
        "tech_rows": [
            ["\u540e\u7aef", "PHP (4/5/8.x), JavaScript/Node.js, TypeScript, Python (FastAPI), Go, Rust, C#, Ruby"],
            ["\u524d\u7aef", "HTML, CSS, JavaScript"],
            ["\u6570\u636e\u5e93", "SQL Server, MySQL/MariaDB, PostgreSQL, MongoDB, Redis, SQLite, DuckDB"],
            ["\u670d\u52a1\u5668/\u73af\u5883", "Docker, Kubernetes, Linux, Windows Server, Apache"],
            ["\u4e91/\u57fa\u7840\u8bbe\u65bd", "Terraform, AWS (S3, Amplify, CloudFront), OIDC, FinOps/Budgets, CI/CD (GitHub Actions/GitLab CI)"],
            ["\u53ef\u89c2\u6d4b\u6027", "Prometheus, Grafana"],
            ["\u8d28\u91cf/\u5b89\u5168", "Hardening, secret scanning (Gitleaks, TruffleHog), \u53cd\u6ce8\u5165, Trivy, pip-audit"],
            ["\u97e7\u6027", "Circuit breakers, Idempotency"],
            ["AI/\u81ea\u52a8\u5316", "LangGraph, MCP (Model Context Protocol), Ollama, n8n"],
            ["DX", "Hub CLI, doctor/smoke tests"],
        ],
        "style_title": "\u5de5\u4f5c\u98ce\u683c",
        "style": [
            "\u4ee5\u89e3\u51b3\u65b9\u6848\u548c\u7ec6\u8282\u4e3a\u5bfc\u5411",
            "\u8d1f\u8d23\u4e14\u6295\u5165",
            "\u4e0e\u975e\u6280\u672f\u56e2\u961f\u826f\u597d\u6c9f\u901a",
            "\u6301\u7eed\u5b66\u4e60",
        ],
        "obj_title": "\u5f53\u524d\u76ee\u6807",
        "obj": "\u52a0\u5165\u4e00\u4e2a\u56e2\u961f\uff0c\u8d21\u732e\u6211\u5728\u7cfb\u7edf\u73b0\u4ee3\u5316\u3001\u5168\u6808\u5f00\u53d1\u548c\u5e73\u53f0\u8fd0\u8425\u65b9\u9762\u7684\u7ecf\u9a8c\uff0c\u4e3a\u4ee5\u8d28\u91cf\u3001\u97e7\u6027\u548c\u6301\u7eed\u6539\u8fdb\u4e3a\u91cd\u70b9\u7684\u9ad8\u5f71\u54cd\u529b\u9879\u76ee\u505a\u51fa\u8d21\u732e\u3002",
        "ref_title": "\u4e13\u4e1a\u53c2\u8003",
        "ref_name": "Jean Claude Dupry",
        "ref_role": "\u524d\u76f4\u5c5e\u7ecf\u7406",
        "ref_mobile": "\u624b\u673a\uff1a+56 9 9415 6984",
        "footer": "\u4e13\u4e1a\u4f5c\u54c1\u96c6 \u2014 \u7b2c",
    }

    content = T[lang]
    content["projects"] = [
        _PDF_SYMBOLS_RE.sub("", item)
        for item in _refresh_project_descriptions(content["projects"])
    ]
    return content


# ═══════════════════════════════════════════════════════
# PDF BUILDER
# ═══════════════════════════════════════════════════════

LANG_SUFFIX = {
    "es": "", "en": "-english", "pt": "-portuguese",
    "it": "-italian", "fr": "-french", "zh": "-chinese",
}


class PortfolioDoc(SimpleDocTemplate):
    """Custom doc with page footer."""
    def __init__(self, *args, footer_label="", lang="es", **kwargs):
        self._footer_label = footer_label
        self._lang = lang
        super().__init__(*args, **kwargs)

    def afterPage(self):
        c = self.canv
        page_num = c.getPageNumber()
        c.saveState()
        font = _font(self._lang, False)
        c.setFont(font, 8.5)
        c.setFillColor(MUTED)
        c.drawRightString(
            PAGE_W - MARGIN, 0.45 * inch,
            f"{self._footer_label} {page_num}"
        )
        c.restoreState()


def build_portfolio(lang):
    _ZH_CURRENT_LANG["v"] = lang
    T = get_content(lang)
    s = make_styles(lang)
    suffix = LANG_SUFFIX[lang]
    filename = f"portafolio{suffix}.pdf"
    output_path = os.path.join(ASSETS_DIR, filename)

    doc = PortfolioDoc(
        output_path, pagesize=letter,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=0.6 * inch, bottomMargin=0.7 * inch,
        footer_label=T["footer"],
        lang=lang,
    )

    story = []
    usable_w = PAGE_W - 2 * MARGIN

    # ════════════════ PAGE 1 ════════════════

    # ── Name & subtitle ──
    story.append(Paragraph("Vladimir Bernardo Acu\u00f1a Valdebenito", s["name"]))
    story.append(Paragraph(T["subtitle"], s["subtitle"]))
    story.append(hr())

    # ── Contact ──
    cl = T["contact_labels"]
    contact_items = [
        f'{cl["email"]}: {CONTACT["email"]}',
        f'{cl["linkedin"]}: <link href="https://www.{CONTACT["linkedin"]}">{CONTACT["linkedin"]}</link>',
        f'{cl["web"]}: <link href="{CONTACT["web"]}">{CONTACT["web"]}</link>',
        f'{cl["github"]}: <link href="{CONTACT["github"]}">{CONTACT["github"]}</link>',
        f'{cl["gitlab"]}: <link href="{CONTACT["gitlab"]}">{CONTACT["gitlab"]}</link>',
        f'{cl["country"]}: {CONTACT["country"]}',
    ]
    for ci in contact_items:
        story.append(Paragraph(f"\u2022 {ci}", s["contact"]))
    story.append(Spacer(1, 4))

    # ── Introduction ──
    story.append(Paragraph(f"<b>{T['intro_title']}</b>", s["heading"]))
    story.append(hr())
    for p in T["intro"]:
        story.append(Paragraph(p, s["body"]))
    story.append(Spacer(1, 4))

    # ── Value Proposition ──
    story.append(Paragraph(f"<b>{T['vp_title']}</b>", s["heading"]))
    story.append(hr())
    for v in T["vp"]:
        story.append(bullet_p(s["bullet"], v))

    # ════════════════ PAGE 2 ════════════════

    # ── Current Projects ──
    story.append(Paragraph(f"<b>{T['projects_title']}</b>", s["heading"]))
    story.append(hr())
    story.append(Paragraph(T["projects_intro"], s["body"]))
    for p in T["projects"]:
        story.append(KeepTogether([bullet_p(s["bullet"], p)]))
    story.append(Spacer(1, 4))

    # ── Project Links ──
    story.append(Paragraph(f"<b>{T['project_links_title']}</b>", s["subheading"]))
    pll = T["project_link_labels"]
    for key in ["cloud_gh", "cloud_gl", "micro", "social", "docker", "langgraph", "mcp"]:
        url = PROJECT_LINKS[key]
        label = pll[key]
        story.append(Paragraph(
            f'\u2022 {label}: <link href="{url}">{url}</link>', s["link"]
        ))
    story.append(Spacer(1, 6))

    # ── Relevant Experience ──
    story.append(Paragraph(f"<b>{T['exp_title']}</b>", s["heading"]))
    story.append(hr())
    story.append(Paragraph(f"<b>{T['exp_main_org']}</b>", s["subheading"]))
    for item in T["exp_main"]:
        story.append(bullet_p(s["bullet"], item))

    # ════════════════ PAGE 3 ════════════════

    # ── Previous Experience ──
    story.append(Paragraph(f"<b>{T['exp_prev_title']}</b>", s["heading"]))
    story.append(hr())
    for item in T["exp_prev"]:
        story.append(bullet_p(s["bullet"], item))
    story.append(Spacer(1, 4))

    # ── Education ──
    story.append(Paragraph(f"<b>{T['edu_title']}</b>", s["heading"]))
    story.append(hr())
    for item in T["edu"]:
        story.append(bullet_p(s["bullet"], item))
    story.append(Spacer(1, 4))

    # ── Technical Competencies Table ──
    story.append(Paragraph(f"<b>{T['tech_title']}</b>", s["heading"]))
    story.append(hr())

    header = T["tech_header"]
    rows = T["tech_rows"]

    table_data = [[
        Paragraph(f"<b>{header[0]}</b>", s["table_header"]),
        Paragraph(f"<b>{header[1]}</b>", s["table_header"]),
    ]]
    for row in rows:
        table_data.append([
            Paragraph(f"<b>{row[0]}</b>", s["table_cell_bold"]),
            Paragraph(row[1], s["table_cell"]),
        ])

    col_w = [usable_w * 0.22, usable_w * 0.78]
    tech_table = Table(table_data, colWidths=col_w, repeatRows=1)
    tech_style = [
        ("BACKGROUND", (0, 0), (-1, 0), TABLE_HEADER_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 4),
        ("TOPPADDING", (0, 1), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE_COLOR),
        ("INNERGRID", (0, 0), (-1, -1), 0.25, LINE_COLOR),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]
    # Alternating row backgrounds
    for i in range(1, len(table_data)):
        if i % 2 == 0:
            tech_style.append(("BACKGROUND", (0, i), (-1, i), TABLE_ALT_BG))
    tech_table.setStyle(TableStyle(tech_style))
    story.append(tech_table)

    # ════════════════ PAGE 4 ════════════════

    # ── Work Style ──
    story.append(Paragraph(f"<b>{T['style_title']}</b>", s["heading"]))
    story.append(hr())
    for item in T["style"]:
        story.append(bullet_p(s["bullet"], item))
    story.append(Spacer(1, 6))

    # ── Objective ──
    story.append(Paragraph(f"<b>{T['obj_title']}</b>", s["heading"]))
    story.append(hr())
    story.append(Paragraph(T["obj"], s["body"]))
    story.append(Spacer(1, 6))

    # ── References ──
    story.append(Paragraph(f"<b>{T['ref_title']}</b>", s["heading"]))
    story.append(hr())
    story.append(Paragraph(f"<b>{T['ref_name']}</b>", s["subheading"]))
    story.append(Paragraph(T["ref_role"], s["body"]))
    story.append(Paragraph(T["ref_mobile"], s["body"]))

    # ── Build ──
    doc.build(story)
    print(f" [OK] {filename}")
    return output_path


# ═══════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════

def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    print("Generating portfolio PDFs...")
    for lang in ["es", "en", "pt", "it", "fr", "zh"]:
        build_portfolio(lang)
    print("Done. All 6 portfolio PDFs generated.")


if __name__ == "__main__":
    main()
