"""
Genera los documentos ficticios de ejemplo para el agente (empresa: BOB Subastas S.A.C.).

Los documentos son ficticios, creados con fines educativos para este desafio de Alura,
inspirados en informacion publica de https://www.somosbob.com/. No son documentos
internos reales de la empresa.

Uso: .venv/Scripts/python.exe scripts/generate_sample_docs.py
"""
import csv
import json
from pathlib import Path

from docx import Document
from docx.shared import Pt
from openpyxl import Workbook
from openpyxl.styles import Font
from pptx import Presentation
from pptx.util import Inches, Pt as PptPt
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "data" / "sample_docs"

DISCLAIMER = (
    "Documento ficticio generado con fines educativos (desafio Alura). "
    "Inspirado en informacion publica de somosbob.com; no corresponde a un documento interno real de BOB."
)


def pdf_doc(path: Path, title: str, sections: list[tuple[str, str]], table: tuple[list, list] | None = None):
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Disclaimer", fontSize=7, textColor=colors.grey))
    story = [Paragraph(title, styles["Title"]), Spacer(1, 0.4 * cm)]
    for heading, body in sections:
        story.append(Paragraph(heading, styles["Heading2"]))
        for line in body.strip().split("\n"):
            if line.strip():
                story.append(Paragraph(line.strip(), styles["BodyText"]))
        story.append(Spacer(1, 0.3 * cm))
    if table:
        header, rows = table
        data = [header] + rows
        t = Table(data, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.3 * cm))
    story.append(Spacer(1, 1 * cm))
    story.append(Paragraph(DISCLAIMER, styles["Disclaimer"]))
    SimpleDocTemplate(str(path), pagesize=A4).build(story)
    print("PDF:", path)


def docx_doc(path: Path, title: str, sections: list[tuple[str, str]]):
    doc = Document()
    doc.add_heading(title, level=0)
    for heading, body in sections:
        doc.add_heading(heading, level=2)
        for line in body.strip().split("\n"):
            line = line.strip()
            if not line:
                continue
            if line.startswith("- "):
                doc.add_paragraph(line[2:], style="List Bullet")
            else:
                doc.add_paragraph(line)
    footer = doc.add_paragraph(DISCLAIMER)
    footer.runs[0].font.size = Pt(7)
    footer.runs[0].font.color.rgb = None
    doc.save(str(path))
    print("DOCX:", path)


def xlsx_doc(path: Path, sheets: dict[str, tuple[list, list]]):
    wb = Workbook()
    wb.remove(wb.active)
    for name, (header, rows) in sheets.items():
        ws = wb.create_sheet(title=name[:31])
        ws.append(header)
        for cell in ws[1]:
            cell.font = Font(bold=True)
        for row in rows:
            ws.append(row)
        for col in ws.columns:
            width = max(len(str(c.value)) for c in col if c.value is not None) + 2
            ws.column_dimensions[col[0].column_letter].width = min(width, 40)
    wb.save(str(path))
    print("XLSX:", path)


def pptx_doc(path: Path, title: str, subtitle: str, slides: list[tuple[str, list[str]]]):
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle
    for heading, bullets in slides:
        s = prs.slides.add_slide(prs.slide_layouts[1])
        s.shapes.title.text = heading
        body = s.placeholders[1].text_frame
        body.text = bullets[0]
        for b in bullets[1:]:
            p = body.add_paragraph()
            p.text = b
    disclaimer_slide = prs.slides.add_slide(prs.slide_layouts[6])
    tb = disclaimer_slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    tb.text_frame.text = DISCLAIMER
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = PptPt(10)
    prs.save(str(path))
    print("PPTX:", path)


def md_doc(path: Path, content: str):
    path.write_text(content.strip() + f"\n\n---\n*{DISCLAIMER}*\n", encoding="utf-8")
    print("MD:", path)


def html_doc(path: Path, title: str, body_html: str):
    html = f"""<!DOCTYPE html>
<html lang="es">
<head><meta charset="utf-8"><title>{title}</title></head>
<body>
<h1>{title}</h1>
{body_html}
<hr/>
<p><small>{DISCLAIMER}</small></p>
</body>
</html>
"""
    path.write_text(html, encoding="utf-8")
    print("HTML:", path)


def csv_doc(path: Path, header: list, rows: list):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("CSV:", path)


def json_doc(path: Path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("JSON:", path)


# ---------------------------------------------------------------------------
# RH
# ---------------------------------------------------------------------------
docx_doc(
    DOCS / "rh" / "manual_onboarding_bob.docx",
    "Manual de Onboarding - BOB Subastas",
    [
        ("Bienvenida", """
        Bienvenido/a a BOB Subastas S.A.C., el marketplace peruano de subastas industriales
        que conecta a grandes empresas con compradores de vehiculos, maquinaria y activos
        de segundo uso. Nuestra mision es dar una segunda vida a activos industriales de
        forma rapida, segura y transparente, evitando que terminen como chatarra.
        """),
        ("Primera semana", """
        - Dia 1: Bienvenida con People & Culture, entrega de accesos (correo, Slack, Notion, CRM de subastas).
        - Dia 2: Sesion con tu manager directo para revisar objetivos del primer trimestre (OKRs).
        - Dia 3: Shadowing en el area de Operaciones para entender el flujo de un lote, desde la
          recepcion del activo hasta el cierre de la subasta.
        - Dia 5: Reunion de cierre de semana con Recursos Humanos para resolver dudas.
        """),
        ("Estructura organizacional", """
        BOB opera con equipos multidisciplinarios: Operaciones (verificacion y logistica de lotes),
        Comercial (aliados y clientes corporativos), Producto y Tecnologia (plataforma y marketplace),
        Marketing, y Finanzas y Administracion. Cada colaborador reporta a un manager funcional y
        participa en revisiones trimestrales de OKRs.
        """),
        ("Cultura BOB", """
        - Transparencia: "lo que ves es lo que pagas", sin letra chica, tambien puertas adentro.
        - Impacto: cada lote vendido evita que un activo termine como residuo o chatarra.
        - Velocidad: buscamos resultados en 10 dias, desde la publicacion hasta el cierre del lote.
        - Comunidad: fomentamos el aprendizaje continuo y compartir conocimiento entre areas.
        """),
    ],
)

pdf_doc(
    DOCS / "rh" / "politica_vacaciones_beneficios.pdf",
    "Politica de Vacaciones y Beneficios - BOB Subastas",
    [
        ("Vacaciones", """
        Todo colaborador con contrato indeterminado o a plazo fijo mayor a 6 meses acumula
        30 dias calendario de vacaciones por cada anio completo de servicio, conforme a la
        legislacion laboral peruana. Las vacaciones se coordinan con al menos 15 dias de
        anticipacion con el manager directo.
        """),
        ("Beneficios adicionales", """
        - Seguro (EPS) para el colaborador desde el primer dia de ingreso.
        - Media jornada libre el dia de cumpleanos.
        - Bono variable trimestral asociado al cumplimiento de OKRs de area.
        - Acceso a capacitaciones externas (cursos, certificaciones) con presupuesto anual por colaborador.
        - Modalidad de trabajo hibrida: 3 dias presenciales en la oficina de Lima, 2 dias remotos.
        """),
        ("Licencias especiales", """
        Se otorgan licencias con goce de haber para paternidad/maternidad segun ley, y licencias
        adicionales sin goce de haber previa evaluacion de People & Culture para casos justificados.
        """),
    ],
    table=(
        ["Beneficio", "Cobertura", "Elegibilidad"],
        [
            ["Vacaciones", "30 dias calendario/anio", "Desde el anio 1"],
            ["EPS", "Colaborador titular", "Desde el dia 1"],
            ["Bono variable", "Hasta 1 sueldo/trimestre", "Cumplimiento de OKRs"],
            ["Capacitacion", "Hasta S/ 2,000/anio", "Todos los colaboradores"],
        ],
    ),
)

# ---------------------------------------------------------------------------
# Finanzas
# ---------------------------------------------------------------------------
xlsx_doc(
    DOCS / "finanzas" / "estado_resultados_2025.xlsx",
    {
        "Estado de Resultados": (
            ["Concepto", "2024 (USD)", "2025 (USD)"],
            [
                ["Ingresos por comisiones de subasta", 1850000, 2620000],
                ["Ingresos por venta directa (fee fijo)", 620000, 1180000],
                ["Ingresos totales", 2470000, 3800000],
                ["Costo de operaciones (verificacion y logistica)", -740000, -980000],
                ["Utilidad bruta", 1730000, 2820000],
                ["Gastos de personal", -560000, -790000],
                ["Gastos de marketing y comercial", -210000, -340000],
                ["Gastos de tecnologia y plataforma", -180000, -260000],
                ["Gastos administrativos", -150000, -190000],
                ["EBITDA", 630000, 1240000],
            ],
        ),
        "Notas": (
            ["Nota", "Detalle"],
            [
                ["1", "Cifras en dolares americanos (USD), consolidado BOB Subastas S.A.C."],
                ["2", "Ingresos por comisiones: porcentaje cobrado sobre el valor final de cada lote subastado."],
                ["3", "Venta directa: lotes publicados a precio fijo, sin proceso de puja."],
                ["4", "Cifras ficticias con fines ilustrativos para este proyecto."],
            ],
        ),
    },
)

pdf_doc(
    DOCS / "finanzas" / "politica_gastos_viaticos.pdf",
    "Politica de Gastos y Viaticos - BOB Subastas",
    [
        ("Objetivo", """
        Establecer los lineamientos para la rendicion de gastos operativos y viaticos del
        equipo de Operaciones (visitas a plantas de clientes para verificacion de lotes) y
        del equipo Comercial (visitas a aliados y clientes corporativos).
        """),
        ("Procedimiento de rendicion", """
        - Todo gasto debe registrarse en el sistema interno dentro de los 5 dias habiles posteriores al viaje.
        - Se requiere boleta o factura electronica para gastos mayores a S/ 50.
        - Los viaticos por dia completo fuera de Lima incluyen alojamiento, alimentacion y movilidad local.
        - Gastos no sustentados no seran reembolsados.
        """),
        ("Aprobaciones", """
        Gastos hasta S/ 500 son aprobados por el manager directo. Gastos mayores requieren
        aprobacion adicional del area de Finanzas y Administracion.
        """),
    ],
    table=(
        ["Categoria", "Tope diario (S/)", "Requiere sustento"],
        [
            ["Alojamiento (provincia)", "250", "Si"],
            ["Alimentacion", "80", "Si (>S/50)"],
            ["Movilidad local", "60", "Si (>S/50)"],
            ["Movilidad Lima (verificacion de lotes)", "40", "Si (>S/50)"],
        ],
    ),
)

# ---------------------------------------------------------------------------
# Legal
# ---------------------------------------------------------------------------
pdf_doc(
    DOCS / "legal" / "politica_privacidad_datos.pdf",
    "Politica Interna de Privacidad y Proteccion de Datos - BOB Subastas",
    [
        ("Alcance", """
        Esta politica interna complementa la Politica de Privacidad publica de BOB
        (disponible en somosbob.com/legal/politicas-de-privacidad) y establece los
        lineamientos que todo colaborador debe seguir al tratar datos personales de
        usuarios, compradores, vendedores y aliados dentro de la plataforma.
        """),
        ("Principios", """
        - Los datos personales de usuarios del marketplace (nombre, DNI/RUC, telefono, direccion)
          solo se usan para fines de intermediacion de la subasta o venta directa.
        - Ningun colaborador debe exportar bases de datos de usuarios fuera de los sistemas
          autorizados sin aprobacion del area Legal.
        - Los datos de pujas y ofertas se conservan por un plazo maximo de 5 anios para fines
          contables y de resolucion de disputas.
        """),
        ("Cumplimiento normativo", """
        BOB Subastas cumple con la Ley N 29733, Ley de Proteccion de Datos Personales del Peru,
        y su reglamento. Todo incidente de seguridad de datos debe reportarse al area Legal en
        un plazo maximo de 24 horas desde su deteccion.
        """),
    ],
)

docx_doc(
    DOCS / "legal" / "contrato_tipo_aliado_consignante.docx",
    "Contrato Tipo de Consignacion para Aliados - BOB Subastas",
    [
        ("Objeto del contrato", """
        Por el presente documento, la empresa aliada (en adelante, "El Consignante") entrega en
        consignacion a BOB Subastas S.A.C. (en adelante, "BOB") uno o mas activos (vehiculos,
        maquinaria o equipos) para su publicacion y venta a traves del marketplace de BOB,
        ya sea mediante subasta en vivo o venta directa a precio fijo.
        """),
        ("Obligaciones de BOB", """
        - Publicar el lote con fotografias, ficha tecnica y estado operativo verificado.
        - Gestionar el proceso de puja o venta directa de forma transparente.
        - Liquidar al Consignante el monto acordado dentro de los 10 dias habiles posteriores
          al cierre de la venta, descontando la comision pactada.
        """),
        ("Obligaciones del Consignante", """
        - Entregar informacion veraz sobre el estado, antiguedad y documentacion del activo.
        - Permitir el acceso del equipo de Operaciones de BOB para la verificacion fisica del lote.
        - Mantener el activo disponible durante el periodo de publicacion acordado.
        """),
        ("Comision y vigencia", """
        La comision aplicable se rige por la Tabla de Comisiones y Tarifas vigente de BOB.
        El presente contrato tiene vigencia desde su firma hasta el cierre efectivo de la venta
        del lote, o hasta 90 dias calendario, lo que ocurra primero.
        """),
    ],
)

# ---------------------------------------------------------------------------
# Operaciones
# ---------------------------------------------------------------------------
md_doc(
    DOCS / "operaciones" / "manual_proceso_subastas.md",
    """
# Manual del Proceso de Subastas - BOB Subastas

## 1. Ingreso del lote
Un aliado (empresa consignante) registra un activo (vehiculo, maquinaria o equipo) a traves
del formulario "Quiero Vender". El equipo Comercial confirma la informacion basica: categoria,
marca, modelo, anio y ubicacion.

## 2. Verificacion tecnica
El equipo de Operaciones visita la planta o almacen del aliado para:
- Verificar el estado operativo del activo (operativo / no operativo).
- Tomar fotografias y video para la ficha del lote.
- Registrar horometro/kilometraje y numero de serie.

## 3. Publicacion en el marketplace
Con la informacion verificada, Producto genera la ficha del lote en la plataforma, asignando
un codigo unico (formato `L0XXXX_SLXX_VXX`) y publicandolo en la categoria correspondiente
(vehiculos livianos, camiones, maquinaria pesada, equipos de computo, etc.).

## 4. Modalidad de venta
- **Subasta en vivo**: el lote recibe pujas durante una ventana de tiempo definida; gana la
  oferta mas alta al cierre.
- **Venta directa**: el lote se publica a precio fijo y se vende al primer comprador que acepte el precio.

## 5. Cierre y liquidacion
Al cerrar la venta, Finanzas emite la liquidacion al Consignante dentro de los 10 dias habiles,
segun lo definido en el Contrato Tipo de Consignacion.

## Meta de servicio
El objetivo interno de BOB es lograr el cierre de cada lote en un plazo de **10 dias** desde
su publicacion, salvo categorias de alta complejidad (plantas industriales, maquinaria pesada
especializada).
""",
)

pdf_doc(
    DOCS / "operaciones" / "procedimiento_verificacion_lotes.pdf",
    "Procedimiento de Verificacion de Lotes - BOB Subastas",
    [
        ("Objetivo", """
        Estandarizar la inspeccion tecnica que el equipo de Operaciones realiza sobre cada
        activo antes de su publicacion en el marketplace, garantizando informacion veraz para
        compradores.
        """),
        ("Checklist de verificacion", """
        - Estado general: operativo / no operativo / requiere revision.
        - Documentacion: tarjeta de propiedad, SOAT (vehiculos), certificados de mantenimiento.
        - Horometro / kilometraje registrado con fotografia del tablero.
        - Numero de serie / VIN verificado contra documentacion del Consignante.
        - Registro fotografico: minimo 8 fotos (exterior, interior, motor, numero de serie).
        """),
        ("Clasificacion de estado", """
        Cada lote se clasifica como "operativo", "no operativo" u "operativo con observaciones",
        etiqueta que se muestra publicamente en la ficha del lote para transparencia del comprador.
        """),
    ],
)

# ---------------------------------------------------------------------------
# Estrategia
# ---------------------------------------------------------------------------
pptx_doc(
    DOCS / "estrategia" / "roadmap_producto_2026.pptx",
    "Roadmap de Producto 2026",
    "BOB Subastas - Plataforma y Marketplace",
    [
        ("Vision 2026", [
            "Consolidar a BOB como el marketplace lider de activos industriales de segundo uso en Peru",
            "Expandir a nuevas categorias: mineria subterranea, equipos de perforacion, produccion de concreto",
            "Explorar expansion regional en LatAm en categorias de maquinaria pesada",
        ]),
        ("Iniciativas de plataforma", [
            "Rediseno del flujo de subastas en vivo con notificaciones en tiempo real",
            "Nuevo modulo de 'Aliados' con panel de seguimiento de lotes consignados",
            "Integracion de firma digital para contratos de consignacion",
            "Mejoras de busqueda y filtros por categoria, ubicacion y estado operativo",
        ]),
        ("Metas de impacto", [
            "Superar los US$5M transaccionados en el anio",
            "Aumentar a 70+ clientes corporativos recurrentes",
            "Incrementar toneladas de CO2 evitadas mediante reuso de activos",
        ]),
        ("Hitos trimestrales", [
            "Q1: Lanzamiento de nuevas categorias de maquinaria especializada",
            "Q2: Nuevo panel de aliados y firma digital",
            "Q3: Piloto de expansion regional",
            "Q4: Balance de impacto anual y renovacion de metas 2027",
        ]),
    ],
)

# ---------------------------------------------------------------------------
# Marketing
# ---------------------------------------------------------------------------
xlsx_doc(
    DOCS / "marketing" / "tabla_comisiones_tarifas.xlsx",
    {
        "Comisiones": (
            ["Categoria", "Modalidad", "Comision BOB", "Comision minima"],
            [
                ["Autos y vehiculos livianos", "Subasta en vivo", "8%", "USD 150"],
                ["Camiones y vehiculos pesados", "Subasta en vivo", "7%", "USD 300"],
                ["Maquinaria pesada", "Subasta en vivo", "6%", "USD 500"],
                ["Maquinaria liviana / equipos menores", "Venta directa", "10%", "USD 50"],
                ["Equipos de computo", "Venta directa", "12%", "USD 20"],
                ["Chatarra y RAEE", "Venta directa", "15%", "USD 20"],
            ],
        ),
    },
)

pptx_doc(
    DOCS / "marketing" / "pitch_deck_resumen.pptx",
    "BOB Subastas",
    "Marketplace de activos industriales de segundo uso",
    [
        ("El problema", [
            "Las grandes empresas acumulan vehiculos, maquinaria y equipos que dejan de usar",
            "Venderlos de forma tradicional es lento, opaco y con alta friccion",
            "Gran parte termina como chatarra, generando impacto ambiental negativo",
        ]),
        ("La solucion", [
            "Marketplace de subastas industriales rapido, seguro y transparente",
            "Verificacion tecnica de cada lote por el equipo de Operaciones de BOB",
            "Resultados en un promedio de 10 dias desde la publicacion",
        ]),
        ("Impacto a la fecha", [
            "US$3.8M transaccionados",
            "45+ clientes corporativos recurrentes",
            "+3,000 toneladas vendidas",
            "+15,000 toneladas de CO2 evitadas",
            "240,000 arboles cultivados en 10 anios (programa de compensacion ambiental)",
        ]),
        ("Reconocimientos", [
            "Grant del Batch 2022-II, aceleradora de negocios UPC",
            "Top 500 proyectos de mayor impacto social y ambiental a nivel mundial",
            "Finalista categoria Tech for Good",
            "Ganador Innovacion Empresarial 2023, Ministerio de la Produccion",
            "Ranking Forbes de las 100 mejores startups en Peru",
        ]),
    ],
)

# ---------------------------------------------------------------------------
# Datos y Sistemas
# ---------------------------------------------------------------------------
json_doc(
    DOCS / "datos_sistemas" / "catalogo_apis_internas.json",
    {
        "servicio": "BOB Marketplace API",
        "version": "2.4.0",
        "descripcion": "Catalogo de APIs internas que dan soporte al marketplace de subastas de BOB.",
        "endpoints": [
            {
                "nombre": "Lotes",
                "base_path": "/api/v2/lotes",
                "metodos": ["GET", "POST", "PATCH"],
                "descripcion": "CRUD de lotes (vehiculos, maquinaria, equipos) publicados en el marketplace.",
            },
            {
                "nombre": "Subastas",
                "base_path": "/api/v2/subastas",
                "metodos": ["GET", "POST"],
                "descripcion": "Gestion de ventanas de subasta en vivo asociadas a un lote.",
            },
            {
                "nombre": "Pujas",
                "base_path": "/api/v2/pujas",
                "metodos": ["GET", "POST"],
                "descripcion": "Registro de ofertas/pujas de compradores sobre un lote en subasta.",
            },
            {
                "nombre": "Aliados",
                "base_path": "/api/v2/aliados",
                "metodos": ["GET", "POST", "PATCH"],
                "descripcion": "Empresas consignantes (aliados) y sus lotes asociados.",
            },
            {
                "nombre": "Liquidaciones",
                "base_path": "/api/v2/liquidaciones",
                "metodos": ["GET", "POST"],
                "descripcion": "Calculo y registro de liquidaciones a aliados tras el cierre de un lote.",
            },
        ],
        "autenticacion": "OAuth2 client-credentials, tokens de corta duracion (15 min)",
        "entorno": {
            "produccion": "https://api.somosbob.com",
            "staging": "https://api-staging.somosbob.com",
        },
    },
)

csv_doc(
    DOCS / "datos_sistemas" / "base_lotes_demo.csv",
    ["codigo_lote", "categoria", "marca", "anio", "ubicacion", "estado", "precio_usd", "modalidad"],
    [
        ["L01874_SL01_V03", "Vehiculos livianos", "Peugeot", 2021, "Miraflores, Lima", "operativo", 8000, "venta_directa"],
        ["L01859_SL02_V01", "Maquinaria pesada", "Caterpillar", 1979, "Arequipa", "operativo", 58947.37, "subasta"],
        ["L01866_SL01_V01", "Maquinaria pesada", "Caterpillar", 2023, "Lima", "operativo", 198798.95, "venta_directa"],
        ["L01866_SL04_V01", "Maquinaria pesada", "Komatsu", 2022, "Lima", "operativo", 192774.74, "venta_directa"],
        ["L01866_SL07_V01", "Equipos de carga", "Bomag", 2022, "Lima", "operativo", 33735.57, "venta_directa"],
        ["L01866_SL14_V01", "Equipos de izaje", "JLG", 2024, "Lima", "operativo", 45784.24, "venta_directa"],
        ["L01926_SL01_V01", "Plantas industriales", "N/A", 2020, "Cusco", "operativo", 76000.00, "subasta"],
        ["L01921_SL01_V01", "Plantas industriales", "N/A", 2019, "Trujillo", "operativo con observaciones", 54000.00, "subasta"],
    ],
)

# ---------------------------------------------------------------------------
# Comunicacion Interna
# ---------------------------------------------------------------------------
html_doc(
    DOCS / "comunicacion" / "comunicado_forbes_100.html",
    "Comunicado interno: BOB en el ranking Forbes 100",
    """
<p>Equipo BOB,</p>
<p>Con mucho orgullo compartimos que <strong>BOB Subastas</strong> fue reconocida dentro del
ranking <em>Forbes de las 100 mejores startups en Peru</em>, que destaca a las empresas mas
atractivas del sector tecnologico y a las lideres en innovacion.</p>
<p>Este logro es resultado directo del trabajo de todas las areas: Operaciones que verifica
cada lote con rigurosidad, Comercial que construye relaciones de confianza con nuestros aliados,
Producto y Tecnologia que sostienen la plataforma, y Marketing y Finanzas que hacen posible
que cada subasta cierre en tiempo record.</p>
<ul>
  <li>US$3.8M transaccionados a la fecha</li>
  <li>45+ clientes corporativos recurrentes</li>
  <li>+15,000 toneladas de CO2 evitadas gracias al reuso de activos</li>
</ul>
<p>Gracias por seguir construyendo un marketplace mas transparente y sostenible para la industria.</p>
<p>— People &amp; Culture, BOB Subastas</p>
""",
)

md_doc(
    DOCS / "comunicacion" / "newsletter_julio_2026.md",
    """
# Newsletter Interno BOB - Julio 2026

## Lo mas destacado del mes
- Cerramos el mes con **12 lotes de maquinaria pesada** vendidos en subasta en vivo.
- Nuevo aliado corporativo incorporado en el sector de construccion e infraestructura.
- El equipo de Operaciones incorporo dos nuevos especialistas en verificacion de plantas industriales.

## Metricas del mes
| Indicador | Julio 2026 |
|---|---|
| Lotes publicados | 86 |
| Lotes cerrados | 71 |
| Tiempo promedio de cierre | 9.4 dias |
| Nuevos clientes recurrentes | 3 |

## Recordatorios
- La revision de OKRs del Q3 se realiza la primera semana de agosto.
- Recuerda registrar tus gastos de viaje dentro de los 5 dias habiles posteriores al viaje,
  segun la Politica de Gastos y Viaticos.

## Proximos eventos
- Live de subastas especial "Maquinaria de construccion" transmitido en TikTok.
- Taller interno de verificacion tecnica de lotes, a cargo del equipo de Operaciones.
""",
)

print("\nGeneracion de documentos de ejemplo completada.")
