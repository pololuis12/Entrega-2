from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document()

# ── Estilos globales ──────────────────────────────────────────────────────────
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)

def set_col_width(table, col_idx, width_cm):
    for row in table.rows:
        row.cells[col_idx].width = Cm(width_cm)

def add_heading(doc, text, level=1, color=None):
    h = doc.add_heading(text, level=level)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in h.runs:
        run.font.name = 'Calibri'
        if color:
            run.font.color.rgb = RGBColor(*color)
    return h

def add_paragraph(doc, text='', bold=False, italic=False, size=11, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Inches(0.4)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = 'Calibri'
    return p

def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.4)
    if bold_prefix:
        r1 = p.add_run(bold_prefix)
        r1.bold = True
        r1.font.name = 'Calibri'
        r1.font.size = Pt(11)
        r2 = p.add_run(text)
        r2.font.name = 'Calibri'
        r2.font.size = Pt(11)
    else:
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)

def add_code_block(doc, code):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.4)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    shading = OxmlElement('w:shd')
    shading.set(qn('w:val'), 'clear')
    shading.set(qn('w:color'), 'auto')
    shading.set(qn('w:fill'), 'F2F2F2')
    p._p.get_or_add_pPr().append(shading)
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)

def add_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        for run in hdr[i].paragraphs[0].runs:
            run.bold = True
            run.font.name = 'Calibri'
            run.font.size = Pt(10)
        shading = OxmlElement('w:shd')
        shading.set(qn('w:val'), 'clear')
        shading.set(qn('w:color'), 'auto')
        shading.set(qn('w:fill'), '1F4E79')
        hdr[i]._tc.get_or_add_tcPr().append(shading)
        for para in hdr[i].paragraphs:
            for run in para.runs:
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for row_data in rows:
        row = table.add_row().cells
        for i, cell_text in enumerate(row_data):
            row[i].text = cell_text
            for para in row[i].paragraphs:
                for run in para.runs:
                    run.font.name = 'Calibri'
                    run.font.size = Pt(10)
    if col_widths:
        for i, w in enumerate(col_widths):
            set_col_width(table, i, w)
    return table

# ─────────────────────────────────────────────────────────────────────────────
# PORTADA
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('SISTEMA DE RESERVAS DE SALAS')
r.bold = True
r.font.size = Pt(20)
r.font.name = 'Calibri'
r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = sub.add_run('Propuesta Técnica — Producto Mínimo Viable (PMV)')
r2.font.size = Pt(14)
r2.font.name = 'Calibri'
r2.italic = True

doc.add_paragraph()

info_lines = [
    ('Entrega:', 'Entrega 2'),
    ('Repositorio:', 'https://github.com/pololuis12/Entrega2'),
    ('Tecnología:', 'Python / Flask · PostgreSQL · Docker · GitHub Actions'),
    ('Fecha:', '2026'),
]
for label, value in info_lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_label = p.add_run(f'{label} ')
    r_label.bold = True
    r_label.font.name = 'Calibri'
    r_label.font.size = Pt(12)
    r_val = p.add_run(value)
    r_val.font.name = 'Calibri'
    r_val.font.size = Pt(12)

doc.add_page_break()

# ─────────────────────────────────────────────────────────────────────────────
# 1. OBJETIVO GENERAL
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, '1. Objetivo General', level=1, color=(0x1F, 0x4E, 0x79))
add_paragraph(doc,
    'Desarrollar un sistema web de reservas de salas que permita optimizar la ocupación '
    'de los espacios físicos de una pequeña empresa, automatizando la gestión de agendas '
    'y eliminando los conflictos de horario mediante la verificación en tiempo real de la '
    'disponibilidad de cada sala.')

# ─────────────────────────────────────────────────────────────────────────────
# 2. OBJETIVOS ESPECÍFICOS
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '2. Objetivos Específicos', level=1, color=(0x1F, 0x4E, 0x79))

add_bullet(doc,
    ' Implementar un módulo de administración que permita registrar, modificar y eliminar '
    'usuarios (con roles diferenciados: administrador y usuario regular) y salas (con '
    'atributos de nombre, capacidad y descripción), garantizando el control de acceso '
    'basado en permisos.',
    bold_prefix='Gestión de usuarios y salas: ')

add_bullet(doc,
    ' Desarrollar el mecanismo de verificación de disponibilidad que impida la creación '
    'de reservas que se solapen temporalmente en una misma sala, asegurando que el sistema '
    'compruebe la inexistencia de registros activos cuyo rango [fecha_inicio, fecha_fin) '
    'se intersecte con el rango solicitado.',
    bold_prefix='Lógica de reservas sin traslapes: ')

add_bullet(doc,
    ' Proveer una interfaz web centralizada desde la cual el administrador pueda visualizar '
    'la totalidad de las reservas activas, gestionar los usuarios registrados y administrar '
    'el catálogo de salas, sin necesidad de acceso directo a la base de datos.',
    bold_prefix='Panel de administración: ')

# ─────────────────────────────────────────────────────────────────────────────
# 3. DESCRIPCIÓN DEL PROBLEMA
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '3. Descripción del Problema', level=1, color=(0x1F, 0x4E, 0x79))
add_paragraph(doc,
    'En el contexto de una pequeña empresa que comparte espacios físicos entre múltiples '
    'equipos de trabajo, la gestión manual de las reservas de salas de reuniones, '
    'conferencias y entrevistas genera de manera recurrente los siguientes problemas:')

add_bullet(doc,
    ' La ausencia de un sistema centralizado provoca que dos o más equipos reserven la '
    'misma sala para el mismo horario, resultando en interrupciones operativas y '
    'situaciones de confrontación.',
    bold_prefix='Conflictos de agenda: ')

add_bullet(doc,
    ' Los colaboradores no cuentan con una fuente única de información para conocer el '
    'estado actual de las salas, lo que obliga a consultas informales por correo '
    'electrónico o mensajería que demoran el proceso y generan incertidumbre.',
    bold_prefix='Falta de visibilidad de disponibilidad: ')

add_bullet(doc,
    ' Sin métricas ni registros estructurados, la empresa no puede identificar qué salas '
    'se encuentran subutilizadas ni en qué franjas horarias existe mayor demanda, '
    'imposibilitando una planificación estratégica del espacio.',
    bold_prefix='Uso ineficiente de los recursos físicos: ')

# ─────────────────────────────────────────────────────────────────────────────
# 4. JUSTIFICACIÓN
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '4. Justificación', level=1, color=(0x1F, 0x4E, 0x79))
add_paragraph(doc,
    'La implementación de un sistema de reservas de salas digitalizado representa una '
    'solución directa a los problemas descritos, aportando los siguientes beneficios:')

add_bullet(doc,
    ' Al delegar en el sistema la verificación de disponibilidad y la detección de '
    'conflictos, se elimina la intervención manual de un responsable administrativo, '
    'reduciendo la carga operativa y los tiempos de respuesta de minutos u horas a segundos.',
    bold_prefix='Automatización del proceso de reserva: ')

add_bullet(doc,
    ' La centralización de la información en una base de datos relacional reemplaza el '
    'uso de hojas de cálculo, agendas físicas o cadenas de correos electrónicos, '
    'fuentes propensas a errores humanos, inconsistencias y pérdida de información.',
    bold_prefix='Reducción de la burocracia administrativa: ')

add_bullet(doc,
    ' El sistema mantiene un historial completo de reservas por usuario y por sala, '
    'permitiendo al administrador obtener visibilidad histórica de la ocupación y '
    'fundamentar decisiones de gestión con datos objetivos.',
    bold_prefix='Trazabilidad y auditoría: ')

add_bullet(doc,
    ' Al tratarse de una aplicación web contenerizada con Docker, es accesible desde '
    'cualquier dispositivo con navegador y su arquitectura permite escalar los recursos '
    'de forma independiente sin rediseñar la aplicación.',
    bold_prefix='Accesibilidad y escalabilidad: ')

# ─────────────────────────────────────────────────────────────────────────────
# 5. PREGUNTA DE INVESTIGACIÓN
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '5. Pregunta de Investigación', level=1, color=(0x1F, 0x4E, 0x79))

p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.4)
shading = OxmlElement('w:shd')
shading.set(qn('w:val'), 'clear')
shading.set(qn('w:color'), 'auto')
shading.set(qn('w:fill'), 'DEEAF1')
p._p.get_or_add_pPr().append(shading)
run = p.add_run(
    '¿De qué manera la implementación de un sistema web de reservas de salas, con '
    'validación automática de disponibilidad y despliegue continuo mediante contenedores '
    'Docker y GitHub Actions, contribuye a la optimización de la ocupación de espacios '
    'físicos y a la reducción de conflictos de agenda en una pequeña empresa?')
run.italic = True
run.font.name = 'Calibri'
run.font.size = Pt(11)

# ─────────────────────────────────────────────────────────────────────────────
# 6. ARQUITECTURA TÉCNICA
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '6. Arquitectura Técnica', level=1, color=(0x1F, 0x4E, 0x79))

add_heading(doc, '6.1 Stack Tecnológico', level=2)
add_paragraph(doc,
    'El sistema está construido sobre el siguiente conjunto de tecnologías, seleccionadas '
    'por su madurez, documentación y adecuación al alcance del PMV:')
doc.add_paragraph()

add_table(doc,
    headers=['Capa', 'Tecnología', 'Versión', 'Justificación'],
    rows=[
        ['Backend', 'Python / Flask', '3.11 / 3.1.3', 'Framework ligero, ideal para aplicaciones web de tamaño mediano'],
        ['ORM / Base de datos', 'Flask-SQLAlchemy + PostgreSQL', '3.1.1 / 15', 'ORM robusto sobre motor relacional confiable'],
        ['Autenticación', 'Flask-Login', '0.6.3', 'Gestión de sesiones con control de roles'],
        ['Frontend', 'Jinja2 + Bootstrap 5', '— / 5.3.3', 'Plantillas server-side; interfaz responsive sin JS adicional'],
        ['Contenerización', 'Docker + Docker Compose', '—', 'Aislamiento, portabilidad y orquestación multi-contenedor'],
        ['CI/CD', 'GitHub Actions', '—', 'Integración continua automática ante cada push a main'],
    ],
    col_widths=[3.5, 4.5, 3.0, 6.5]
)

doc.add_paragraph()
add_heading(doc, '6.2 Modelo de Datos', level=2)
add_paragraph(doc,
    'El modelo relacional se compone de tres entidades principales:')

add_code_block(doc,
    'usuarios (id, nombre, email, password_hash, rol)\n'
    '    │\n'
    '    └──< reservas (id, id_usuario, id_sala, fecha_inicio, fecha_fin, estado)\n'
    '                                    │\n'
    'salas (id, nombre, capacidad, desc) >──┘')

doc.add_paragraph()
add_paragraph(doc, 'Restricción de integridad temporal — lógica anti-traslape:', bold=True)
add_paragraph(doc,
    'Al registrar una nueva reserva para la sala S en el intervalo [T1, T2), el sistema '
    'ejecuta la siguiente verificación:')

add_code_block(doc,
    'Reserva.query.filter(\n'
    '    Reserva.id_sala  == S,\n'
    '    Reserva.estado   == "activa",\n'
    '    Reserva.fecha_inicio < T2,   # existente comienza antes de que la nueva termine\n'
    '    Reserva.fecha_fin    > T1,   # existente termina después de que la nueva comienza\n'
    ')')

add_paragraph(doc,
    'Si la consulta retorna algún resultado, la solicitud es rechazada y el usuario '
    'recibe un mensaje de error descriptivo. Esta condición cubre todos los casos de '
    'solapamiento parcial y total entre intervalos temporales.')

doc.add_paragraph()
add_heading(doc, '6.3 Arquitectura de Contenedores', level=2)
add_paragraph(doc,
    'La aplicación se despliega mediante dos contenedores Docker orquestados con Docker Compose:')

add_code_block(doc,
    '┌──────────────────────────────────────────┐\n'
    '│          Docker Compose Network          │\n'
    '│                                          │\n'
    '│  ┌─────────────────┐  ┌───────────────┐  │\n'
    '│  │  web            │  │  db           │  │\n'
    '│  │  Flask : 5000   │─▶│  PostgreSQL   │  │\n'
    '│  │  (entrega2-web) │  │  : 5432       │  │\n'
    '│  └────────┬────────┘  └───────────────┘  │\n'
    '└───────────┼──────────────────────────────┘\n'
    '      Host :5000\n'
    '      http://localhost:5000')

doc.add_paragraph()
add_bullet(doc,
    ' Construido desde python:3.11-slim. Ejecuta la aplicación Flask y se conecta '
    'al contenedor db mediante hostname de servicio.',
    bold_prefix='Contenedor web: ')
add_bullet(doc,
    ' Imagen oficial postgres:15-alpine. Almacena los datos en un volumen '
    'persistente (postgres_data). Solo accesible dentro de la red interna de Compose.',
    bold_prefix='Contenedor db: ')
add_bullet(doc,
    ' El servicio web espera a que db supere la verificación pg_isready antes '
    'de intentar conectarse, evitando fallos en el arranque.',
    bold_prefix='Healthcheck: ')

doc.add_paragraph()
add_heading(doc, '6.4 Pipeline de Integración Continua (CI/CD)', level=2)
add_paragraph(doc,
    'Se configuró un workflow de GitHub Actions (.github/workflows/ci.yml) que se '
    'activa automáticamente ante cada push o pull request sobre la rama main. '
    'El pipeline ejecuta las siguientes etapas en un entorno ubuntu-latest:')

add_code_block(doc,
    'Push a rama main\n'
    '      │\n'
    '      ▼\n'
    '① Clonar repositorio    (actions/checkout@v4)\n'
    '      │\n'
    '      ▼\n'
    '② Construir contenedores (docker compose up -d --build)\n'
    '      │\n'
    '      ▼\n'
    '③ Espera activa máx. 90s → curl /login devuelve 200 OK\n'
    '      │\n'
    '      ▼\n'
    '④ Verificar estado       (docker compose ps)\n'
    '      │\n'
    '      ▼\n'
    '⑤ Prueba GET /login  → HTTP 200\n'
    '   Prueba GET /dashboard → HTTP 302 (redirige a login)\n'
    '      │\n'
    '      ▼\n'
    '⑥ (si falla) Mostrar logs (docker compose logs)')

# ─────────────────────────────────────────────────────────────────────────────
# 7. FUNCIONALIDADES DEL PMV
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '7. Funcionalidades del PMV', level=1, color=(0x1F, 0x4E, 0x79))

add_table(doc,
    headers=['Módulo', 'Funcionalidad', 'Rol requerido'],
    rows=[
        ['Autenticación', 'Login y Logout con sesión segura', 'Todos'],
        ['Dashboard', 'Vista de próximas reservas activas', 'Todos'],
        ['Salas', 'Listado de salas disponibles', 'Todos'],
        ['Salas', 'Crear, editar y eliminar salas', 'Administrador'],
        ['Reservas', 'Crear nueva reserva con validación de traslape', 'Todos'],
        ['Reservas', 'Cancelar reserva propia', 'Usuario propietario'],
        ['Reservas', 'Ver y cancelar cualquier reserva', 'Administrador'],
        ['Administración', 'Gestión de usuarios (crear, eliminar)', 'Administrador'],
    ],
    col_widths=[4.0, 8.0, 4.5]
)

# ─────────────────────────────────────────────────────────────────────────────
# 8. INSTRUCCIONES DE DESPLIEGUE
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '8. Instrucciones de Despliegue', level=1, color=(0x1F, 0x4E, 0x79))

add_paragraph(doc, 'Requisitos previos:', bold=True)
add_bullet(doc, 'Docker Desktop instalado y en ejecución')
add_bullet(doc, 'Git')

doc.add_paragraph()
add_paragraph(doc, 'Pasos de ejecución:', bold=True)

add_code_block(doc,
    '# Clonar el repositorio\n'
    'git clone https://github.com/pololuis12/Entrega2.git\n'
    'cd Entrega2\n\n'
    '# Construir y levantar los contenedores\n'
    'docker compose up --build -d\n\n'
    '# Acceder a la aplicación\n'
    '# http://localhost:5000\n\n'
    '# Credenciales demo\n'
    '# Admin:   admin@reservas.com   /  admin123\n'
    '# Usuario: usuario@reservas.com /  usuario123\n\n'
    '# Detener la aplicación\n'
    'docker compose down')

# ─────────────────────────────────────────────────────────────────────────────
# 9. CONCLUSIÓN
# ─────────────────────────────────────────────────────────────────────────────
doc.add_paragraph()
add_heading(doc, '9. Conclusión', level=1, color=(0x1F, 0x4E, 0x79))
add_paragraph(doc,
    'El presente proyecto cumple con los requisitos establecidos para la Entrega 2: '
    'se desarrolló un Producto Mínimo Viable de un sistema web de reservas de salas '
    'publicado en GitHub, implementado con Python/Flask y PostgreSQL desplegados mediante '
    'Docker Compose, con una lógica de validación de disponibilidad sin traslapes '
    'correctamente implementada y un pipeline de integración continua funcional a través '
    'de GitHub Actions. El sistema provee las tres funcionalidades centrales requeridas: '
    'gestión de usuarios y salas, reservas con verificación de conflictos de horario, '
    'y un panel de administración centralizado, cumpliendo con el alcance de un Producto '
    'Mínimo Viable adecuado para el entorno académico.')

# ─────────────────────────────────────────────────────────────────────────────
# Guardar
# ─────────────────────────────────────────────────────────────────────────────
output_path = r'C:\mi-proyecto-docker\Entrega2\Entrega2_Sistema_Reservas.docx'
doc.save(output_path)
print(f'Documento guardado en: {output_path}')
