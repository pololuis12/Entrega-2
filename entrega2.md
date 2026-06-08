# Entrega 2 — Sistema de Reservas de Salas
## Propuesta Técnica — Producto Mínimo Viable (PMV)

---

## Repositorio

El proyecto se encuentra disponible en el siguiente repositorio:
**https://github.com/pololuis12/Entrega-2**

---

## 1. Objetivo General

Desarrollar un sistema web de reservas de salas que permita optimizar la ocupación de los espacios físicos de una pequeña empresa, automatizando la gestión de agendas y eliminando los conflictos de horario mediante la verificación en tiempo real de la disponibilidad de cada sala.

---

## 2. Objetivos Específicos

1. **Gestión de usuarios y salas:** Implementar un módulo de administración que permita registrar, modificar y eliminar usuarios (con roles diferenciados: administrador y usuario regular) y salas (con atributos de nombre, capacidad y descripción), garantizando el control de acceso basado en permisos.

2. **Lógica de reservas sin traslapes:** Desarrollar el mecanismo de verificación de disponibilidad que impida la creación de reservas que se solapen temporalmente en una misma sala, asegurando que, para cualquier nueva solicitud de reserva, el sistema compruebe la inexistencia de registros activos cuyo rango `[fecha_inicio, fecha_fin)` se intersecte con el rango solicitado.

3. **Panel de administración:** Proveer una interfaz web centralizada desde la cual el administrador del sistema pueda visualizar la totalidad de las reservas activas, gestionar los usuarios registrados y administrar el catálogo de salas, sin necesidad de acceso directo a la base de datos.

---

## 3. Descripción del Problema

En el contexto de una pequeña empresa que comparte espacios físicos entre múltiples equipos de trabajo, la gestión manual de las reservas de salas de reuniones, conferencias y entrevistas genera de manera recurrente los siguientes problemas:

- **Conflictos de agenda:** La ausencia de un sistema centralizado provoca que dos o más equipos reserven la misma sala para el mismo horario, resultando en interrupciones operativas y situaciones de confrontación.

- **Falta de visibilidad de la disponibilidad:** Los colaboradores no cuentan con una fuente única de información para conocer el estado actual de las salas, lo que obliga a consultas informales por correo electrónico o mensajería instantánea que demoran el proceso y generan incertidumbre.

- **Uso ineficiente de los recursos físicos:** Sin métricas ni registros estructurados, la empresa no puede identificar qué salas se encuentran subutilizadas ni en qué franjas horarias existe mayor demanda, imposibilitando una planificación estratégica del espacio.

Estos problemas se traducen en pérdidas de tiempo productivo, deterioro del ambiente laboral y una administración reactiva en lugar de preventiva.

---

## 4. Justificación

La implementación de un sistema de reservas de salas digitalizado representa una solución directa a los problemas descritos, aportando los siguientes beneficios concretos:

- **Automatización del proceso de reserva:** Al delegar en el sistema la verificación de disponibilidad y la detección de conflictos, se elimina la intervención manual de un responsable administrativo, reduciendo la carga operativa y los tiempos de respuesta de minutos u horas a segundos.

- **Reducción de la burocracia administrativa:** La centralización de la información en una base de datos relacional reemplaza el uso de hojas de cálculo compartidas, agendas físicas o cadenas de correos electrónicos, fuentes propensas a errores humanos, inconsistencias y pérdida de información.

- **Trazabilidad y auditoría:** El sistema mantiene un historial completo de reservas por usuario y por sala, lo que permite al administrador obtener visibilidad histórica de la ocupación de espacios y fundamentar decisiones de gestión con datos objetivos.

- **Accesibilidad y escalabilidad:** Al tratarse de una aplicación web desplegada mediante contenedores Docker, el sistema es accesible desde cualquier dispositivo con navegador, y su arquitectura permite escalar los recursos de forma independiente sin rediseñar la aplicación.

---

## 5. Pregunta de Investigación

¿De qué manera la implementación de un sistema web de reservas de salas, con validación automática de disponibilidad y despliegue continuo mediante contenedores Docker y GitHub Actions, contribuye a la optimización de la ocupación de espacios físicos y a la reducción de conflictos de agenda en una pequeña empresa?

---

## 6. Arquitectura Técnica

### 6.1 Stack Tecnológico

El sistema está construido sobre el siguiente conjunto de tecnologías, seleccionadas por su madurez, documentación y adecuación al alcance del PMV:

| Capa | Tecnología | Versión | Justificación |
|------|-----------|---------|---------------|
| Backend | Python / Flask | 3.11 / 3.1.3 | Framework ligero, ideal para APIs y aplicaciones web de tamaño mediano |
| ORM / Base de datos | Flask-SQLAlchemy + PostgreSQL | 3.1.1 / 15 | Mapeo objeto-relacional robusto sobre motor de BD relacional confiable |
| Autenticación | Flask-Login | 0.6.3 | Gestión de sesiones de usuario con control de roles |
| Frontend | Jinja2 + Bootstrap 5 | — / 5.3.3 | Plantillas renderizadas en servidor; interfaz responsive sin frameworks JS adicionales |
| Contenerización | Docker + Docker Compose | — | Aislamiento, portabilidad y orquestación multi-contenedor |
| CI/CD | GitHub Actions | — | Integración continua con ejecución automática ante cada push a `main` |

### 6.2 Modelo de Datos

El modelo relacional se compone de tres entidades principales:

```
usuarios (id, nombre, email, password_hash, rol)
    │
    └──< reservas (id, id_usuario, id_sala, fecha_inicio, fecha_fin, estado, created_at)
                                     │
salas (id, nombre, capacidad, desc) >──┘
```

**Restricción de integridad temporal (lógica anti-traslape):**

Al registrar una nueva reserva para la sala `S` en el intervalo `[T1, T2)`, el sistema ejecuta la siguiente verificación:

```python
Reserva.query.filter(
    Reserva.id_sala == S,
    Reserva.estado == 'activa',
    Reserva.fecha_inicio < T2,   # la reserva existente comienza antes de que la nueva termine
    Reserva.fecha_fin   > T1,    # la reserva existente termina después de que la nueva comienza
)
```

Si la consulta retorna algún resultado, la solicitud es rechazada y el usuario recibe un mensaje de error descriptivo. Esta condición cubre todos los casos de solapamiento parcial y total entre intervalos temporales.

### 6.3 Arquitectura de Contenedores

La aplicación se despliega mediante dos contenedores Docker orquestados con Docker Compose:

```
┌─────────────────────────────────────────┐
│           Docker Compose Network        │
│                                         │
│  ┌──────────────┐    ┌───────────────┐  │
│  │  web         │    │  db           │  │
│  │  Flask:5000  │───▶│  PostgreSQL   │  │
│  │  (entrega2-  │    │  :5432        │  │
│  │   web)       │    │  (postgres:15)│  │
│  └──────┬───────┘    └───────────────┘  │
│         │ puerto 5000                   │
└─────────┼───────────────────────────────┘
          │
     Host :5000
     http://localhost:5000
```

- **Contenedor `web`:** Construido desde `python:3.11-slim`. Ejecuta la aplicación Flask, expone el puerto `5000` y se conecta al contenedor `db` mediante el hostname de servicio `db`.
- **Contenedor `db`:** Imagen oficial `postgres:15-alpine`. Almacena de forma persistente el esquema y los datos en un volumen Docker (`postgres_data`). Expone el puerto `5432` únicamente dentro de la red interna de Compose.
- **Healthcheck:** El servicio `web` espera a que `db` supere la verificación `pg_isready` antes de intentar conectarse, garantizando la disponibilidad del motor de base de datos al momento del arranque.

### 6.4 Pipeline de Integración Continua (CI/CD)

Se configuró un workflow de GitHub Actions (`.github/workflows/ci.yml`) que se activa automáticamente ante cada `push` o `pull request` sobre la rama `main`. El pipeline ejecuta las siguientes etapas en un entorno `ubuntu-latest`:

```
Push a main
     │
     ▼
① actions/checkout@v4
   (clona el repositorio)
     │
     ▼
② docker compose up -d --build
   (construye ambas imágenes y levanta los contenedores)
     │
     ▼
③ Espera activa (máx. 90s)
   curl http://localhost:5000/login → 200 OK
     │
     ▼
④ docker compose ps
   (verifica que ambos contenedores estén en estado Running)
     │
     ▼
⑤ Prueba GET /login  → HTTP 200
   Prueba GET /dashboard → HTTP 302
     │
     ▼
⑥ (si falla) docker compose logs
   (diagnóstico automático)
```

Este pipeline garantiza que, ante cualquier cambio en el código fuente, el sistema puede ser construido y desplegado exitosamente en un entorno limpio, y que los endpoints críticos de la aplicación responden correctamente.

---

## 7. Funcionalidades del PMV

| Módulo | Funcionalidad | Rol requerido |
|--------|--------------|---------------|
| Autenticación | Login / Logout con sesión segura | Todos |
| Dashboard | Vista de próximas reservas activas | Todos |
| Salas | Listado de salas disponibles | Todos |
| Salas | Crear, editar y eliminar salas | Administrador |
| Reservas | Crear nueva reserva con validación de traslape | Todos |
| Reservas | Cancelar reserva propia | Usuario propietario |
| Reservas | Ver y cancelar cualquier reserva | Administrador |
| Administración | Gestión de usuarios (crear, eliminar) | Administrador |

---

## 8. Instrucciones de Despliegue

### Requisitos previos
- Docker Desktop instalado y en ejecución
- Git

### Pasos

```bash
# Clonar el repositorio
git clone https://github.com/pololuis12/Entrega2.git
cd Entrega2

# Construir y levantar los contenedores
docker compose up --build -d

# Acceder a la aplicación
# http://localhost:5000

# Credenciales demo
# Admin:   admin@reservas.com   / admin123
# Usuario: usuario@reservas.com / usuario123

# Detener la aplicación
docker compose down
```

---

## 9. Conclusión

El presente proyecto cumple con los requisitos establecidos para la Entrega 2: se desarrolló un Producto Mínimo Viable de un sistema web de reservas de salas publicado en GitHub, implementado con Python/Flask y PostgreSQL desplegados mediante Docker Compose, con una lógica de validación de disponibilidad sin traslapes correctamente implementada y un pipeline de integración continua funcional a través de GitHub Actions. El sistema provee las tres funcionalidades centrales requeridas: gestión de usuarios y salas, reservas con verificación de conflictos de horario, y un panel de administración centralizado.
