# Estrategia de Gestión de Proyecto en DevOps
[Header Ref]: 
[Version]: V1.0
[Status]: Completado / Versión Final



## 1. Ecosistema de Azure DevOps

La gestión técnica de la plataforma BME se divide en dos proyectos estratégicos dentro de Azure DevOps para separar la gobernanza del código de la gestión de negocio:

### 1.1. Repositorio de Código: **Manufacture Quality Products**
Este proyecto centraliza todo el código fuente de la plataforma. Es el núcleo técnico donde se ejecutan los procesos de integración continua.
- **Función:** Almacenamiento de código, gestión de artefactos y despliegues técnicos.
- **Acceso Crítico:** Repositorios Azure.

### 1.2. Gestión de Backlog: **BSEMEA Premium Tire**
Este proyecto se utiliza para la gobernanza funcional y el seguimiento del ciclo de vida del producto.
- **Función:** Gestión de Epics, User Stories, Sprints y priorización de requisitos.
- **Acceso Crítico:** Boards y Backlogs.

> [!NOTE]
> **Migración Pendiente:** Actualmente existe un hito en el backlog para unificar el repositorio y el backlog en un solo proyecto. Esta actividad es de iniciativa y responsabilidad directa del **equipo global de Azure DevOps de Bridgestone**.

---

## 2. Roles y Responsabilidades

Como se ha anticipado, el liderazgo técnico y la administración de estos entornos están centralizados para garantizar la integridad de la plataforma.

*   **Responsable Principal:** **Josu Bartolomé** (Tech Lead).
*   **Alcance de Responsabilidad:**
    *   Administración del repositorio en **Manufacture Quality Products**.
    *   Gestión y auditoría de los flujos de despliegue y automatizaciones.
    *   Garantía de la integridad de los flujos de trabajo (Workflows).
    *   Conocimiento profundo del flujo de despliegue de extremo a extremo.

---

## 3. Gestión de la Demanda y Backlog (Azure Boards)

![Backlog de Epics en Azure Boards - Manufacturing-BME Platforms](Docs/images/backlog_devops.jpg)

La gestión del backlog en **BSEMEA Premium Tire** es flexible y está orientada a la optimización del proceso de entrega. Se organiza mediante un sistema de **Epics** que segmentan el ciclo de vida de cada requerimiento:

### 3.1. Flujo de Definición y Ejecución
- **IDEATION:** Contiene las *Features* y *User Stories* en fase de refinamiento. Son requerimientos con alcance pendiente de cierre con el cliente o bajo asesoramiento técnico. Una vez definidos, se trasladan a **DEMAND MANAGEMENT**.
- **DEMAND MANAGEMENT:** Requerimientos listos para ejecución. Los desarrolladores asumen la responsabilidad de sus entregas y compromisos en este estado.
- **PRIORITY BACKLOG:** Espacio donde se identifican las funcionalidades prioritarias según los criterios del Product Owner (**Pawel Mirowski**).

### 3.2. Operaciones y Mantenimiento
- **SUPPORT AND OPS:** Centraliza el backlog de incidentes y tareas operativas. Incluye una *Feature* dedicada para registrar los *Work Items* asociados a incidencias. Cuando un desarrollador comienza a abordar un incidente específico desde este espacio, crea o asigna una *Feature* de **"Bugs"** en la Epic de **Release** correspondiente para asegurar su trazabilidad y entrega en el despliegue objetivo. Los desarrolladores utilizan esta Epic además para dar visibilidad a actividades de investigación durante las *dailies*.
- **DOCUMENTATION:** Epic destinada a la documentación detallada de la plataforma. Actualmente se encuentra **en pausa** para priorizar la resolución de vulnerabilidades y optimizaciones de rendimiento.
- **LEGACY CODE:** Gestión de refactorizaciones de alto impacto y eliminación de código antiguo. Sigue el mismo flujo de promoción hacia las Releases.

### 3.3. Control de Liberaciones (Releases)
- **RELEASE - [AÑO].[Nº]:** Cada release cuenta con su propia Epic (ej: `RELEASE - 26.02`). Aquí se consolidan los *Work Items* finales para facilitar la generación de notas de entrega y checklists de despliegue.
- **RELEASE - Pending:** Iniciativas iniciadas pero sin fecha de despliegue definida debido a dependencias de terceros, decisiones estratégicas o baja prioridad.

---

## 4. Metodología de Trabajo (Agile)

El ciclo de vida de desarrollo se gestiona bajo un marco ágil estandarizado para todos los equipos que operan con Bridgestone, adaptado a las necesidades específicas del proyecto:
- **Segmentación de Sprints:** Ciclos de trabajo de 2 semanas con fechas de inicio y fin definidas en la configuración de DevOps.
- **Configuración y Seguimiento en DevOps:**
    - **Sprint View:** Los Sprints se asignan formalmente al equipo de **BME Platform**.
    - **Gestión de Capacidad:** Se define la capacidad diaria de cada desarrollador para equilibrar la carga de trabajo y asegurar entregas realistas.
    - **Estimación de Tareas:** El seguimiento se realiza mediante la imputación de estimaciones a cada *Work Item*, permitiendo visualizar en tiempo real el trabajo pendiente vs. la capacidad del equipo.
- **Rituales de Seguimiento:**
    - **Dailies:** Reuniones diarias para sincronización, identificación de bloqueos y refinamiento de tareas.
    - **Retrospectivas:** Sesiones de cierre de sprint para analizar el cumplimiento de compromisos y definir acciones de mejora (*Stop/Start/Continue*).
- **Proceso de Estimación y Refinamiento:**
    - **High-level Estimation:** Sesión colectiva inicial para realizar una aproximación de esfuerzo.
    - **Análisis Detallado:** Un desarrollador específico profundiza en el requerimiento para generar la estimación técnica final.
    - **Priorización:** Las definiciones refinadas se presentan al cliente para decidir su inclusión en el ciclo de desarrollo.

- **Referencia Operativa:** [Gobernanza del Ciclo de Vida de Desarrollo](https://salesbridge.sharepoint.com/:p:/r/teams/BSEMIA-ETRegionalPillar/_layouts/15/Doc2.aspx?action=edit&sourcedoc=%7Bcde7fb7a-9799-488d-9cd6-6b4d7cb275dc%7D&wdExp=TEAMS-TREATMENT&web=1) *(Presentación detallada sobre cómo opera el equipo, el ciclo de vida y las normativas para documentar los detalles dentro de cada Work Item).*

> [!NOTE]
> Dado el tamaño reducido del equipo actual y la incertidumbre de las actividades en ejecución (Legacy code removal && vulnerability fixes), se contempla la gestión por **Hitos (Milestones)** apoyada en herramientas externas (Excel) para un control operativo más ágil, manteniendo siempre los *Work Items* de DevOps como fuente única de verdad para el seguimiento técnico.

---

## 5. Flujo Técnico y Control de Versiones

El equipo de desarrollo opera bajo un esquema de control de versiones estricto, gestionado a través del módulo de repositorios de DevOps.

### 5.1. Definición de Entornos
La plataforma se despliega en tres entornos aislados para garantizar la calidad del ciclo de vida del software:
- **DEV (Desarrollo):** Entorno donde el desarrollador prueba y valida el código de forma integrada inmediatamente después de la aprobación de una Pull Request.
- **QA (Calidad):** Entorno de estabilización y pruebas funcionales. Aquí la QA Tester (**Aida Fernández**) valida que la funcionalidad entregada cumple con los criterios de aceptación acordados.
- **PROD (Producción):** Entorno final orientado al usuario final, que aloja el código certificado.

### 5.2. Estrategia de Ramas (Branches)
Se sigue una estrategia de ramificación estructurada para asegurar que el código en producción sea siempre estable. El flujo de promoción estándar es:
1.  **Support_DevInt:** Integración y despliegue automático a **DEV**.
2.  **Support:** Despliegue automático al entorno de **QA**.
3.  **MASTER:** Rama protegida para **PROD**.

- **Referencia Completa:** [Gobernanza de Despliegues y Ramas (ADOReleases)](https://salesbridge.sharepoint.com/:f:/r/teams/BSEMIA-BMEPlatformDevTeam/Shared%20Documents/BME%20Platform%20Dev%20Team/Documentation/ADOReleases?csf=1&web=1&e=ZlElCg)

### 5.3. Pull Requests (PR)
Mecanismo obligatorio de revisión de código. Los cambios deben superar una evaluación técnica (Calidad) y funcional (QA) antes de su aprobación.
- **Validación Cruzada:** Los desarrolladores del equipo realizan validaciones cruzadas de sus PRs entre ellos como primer filtro técnico.
- **Criterios de Rechazo Técnico (MR):** Los motivos de rechazo detallados atendiendo al stack tecnológico específico se encuentran disponibles en el directorio de referencia de gobernanza.
- **Iniciativa AI PR Reviewer:** Actualmente existe una iniciativa en curso liderada por **Josu Bartolomé** centrada en la optimización de la revisión de Pull Requests mediante **Inteligencia Artificial**, con el propósito de elevar los estándares de calidad de código y optimizar los tiempos de revisión.

---

## 6. Integración Continua y Calidad de Código (CI/CD)

### 6.1. Calidad y Seguridad Estática (Snyk & SonarQube)
Para asegurar la integridad del código fuente y controlar la deuda técnica, el repositorio cuenta con herramientas de análisis automatizado:
- **Snyk:** Actúa como barrera de seguridad en las Pull Requests. Está configurado para **bloquear automáticamente el mergeo (merge)** del código en caso de detectar vulnerabilidades críticas.
- **SonarQube:** El repositorio está vinculado a una suscripción del servicio de SonarQube, lo que permite controlar proactivamente el volumen de vulnerabilidades, *code smells* y la evolución de la deuda técnica.

> [!WARNING]
> **Iniciativa de Expansión (En Pausa):** Se espera ampliar las posibilidades de gestión técnica del proyecto en cuanto a calidad y seguridad, siguiendo las estrategias globales de Bridgestone. Actualmente esta iniciativa está **en pausa** y será necesario alinearse con el equipo de *Integración Continua y Calidad* para promover el resto de iniciativas, que incluyen:
> - Ampliar y configurar el **Coverage de tests unitarios**.
> - Mayor flexibilidad a la hora de poder acceder o escanear el código en diferentes ramas.

### 6.2. Automatización de Despliegues (Pipelines)
El ciclo de construcción y despliegue hacia los entornos está automatizado siguiendo esta secuencia de orquestación:
- **Despliegue a DEV:** El mergeo de código contra la rama `Support_DevInt` genera automáticamente un artefacto de despliegue hacia el entorno de Desarrollo. **El desarrollador** asume la responsabilidad de monitorizar que sus PRs aprobadas lleguen a este entorno para su revisión y validación técnica inmediata.
- **Promoción a QA:** Tras la validación en DEV, el desarrollador confirma con **Josu Bartolomé** la promoción de las funcionalidades a Calidad. Se genera una nueva Pull Request cuya aprobación produce el **artefacto definitivo** que (tras validarse) irá a Producción.
- **Validación Funcional (QA):** Con el artefacto desplegado en QA, **Aida Fernández** procede a realizar la validación funcional completa.
- **Aprobación y Paso a PROD:** Una vez certificado en QA, se acuerda con el cliente la fecha de despliegue en Producción. El pase final requiere la validación y autorización explícita del release por parte de los responsables de negocio (**Saioa Mielgo** o **Pawel Mirowski**).

---

## 7. Gestión de Liberaciones (Release Management)

El proceso de liberación se activa tras un seguimiento diario y una evaluación de factibilidad (assessment) con el equipo y el cliente.

### 7.1. Documentación de Auditoría (Release Audit)
Para cada release, se genera un documento de **Release Audit** alojado en el repositorio de SharePoint organizado por años.
- **Directorio de Gestión:** [BME Platform Release Management (SharePoint)](https://salesbridge.sharepoint.com/:f:/r/teams/BSEMIA-ETRegionalPillar/Shared%20Documents/General/2.-%20BME%20Platform%20Release%20Management?csf=1&web=1&e=9qg0uD)
- **Responsables Involucrados:** Project Manager, Development Tech Lead (Josu Bartolomé) y Client Release Manager.
- **Contenido Crítico:**
    - Fecha acordada de despliegue.
    - Query de DevOps vinculada con los contenidos del release.
    - Desglose de **Work Items** organizados por *Features* y *User Stories*.
    - **Plan de Pruebas y Monitoreo por Feature:** Se incluye una sección específica por cada funcionalidad entregada donde se define el plan de testeo en **PROD** (si aplica) y la estrategia de monitoreo post-despliegue (Datadog, WAF logs, etc.).
    - Indicadores de actualización de Base de Datos (DB Updates).

### 7.2. Control Operativo (Microsoft Loop)
Una vez definida la fecha y el contenido, se activa una **Plantilla de Release en Microsoft Loop**. Este es un documento "vivo" que se alimenta durante todo el ciclo de desarrollo.
- **Referencia de Plantilla:** [Detalle del Release en Loop (Releases)](https://loop.cloud.microsoft/p/eyJ3Ijp7InUiOiJodHRwczovL3NhbGVzYnJpZGdlLnNoYXJlcG9pbnQuY29tLz9uYXY9Y3owbE1rWW1aRDFpSVRoUWVWWkpOVzVuV0RCTE5tNWtlRTV2Y1dJeVZIWkVabFJzYVZsUmVVWk1hbVp1WVZNeFIwNVFMV1ppWkVscmREaFRjMTlTWW5oRmQzSnpkblZ3V213bVpqMHdNVE5JV1VKR05VaFBUazVZVWtSYVVUZFZTa1JhVjB0SldqTkxRMDFZVWtOVEptTTlKbVpzZFdsa1BURSUzRCIsInIiOmZhbHNlfSwicCI6eyJ1IjoiaHR0cHM6Ly9zYWxlc2JyaWRnZS5zaGFyZXBvaW50LmNvbS86Zmw6L3IvY29udGVudHN0b3JhZ2UvQ1NQXzIzOTVmY2YwLWUwOTktNDI1Zi1iYTlkLWRjNGRhMmE2ZjY0ZS9Eb2N1bWVudCUyMExpYnJhcnkvTG9vcEFwcERhdGEvVW50aXRsZWQubG9vcD9kPXdiMGQyODQ4YzZhNDk0MTJkOTYxNjk0YTkxMjBlYTZiNiZjc2Y9MSZ3ZWI9MSZuYXY9Y3owbE1rWmpiMjUwWlc1MGMzUnZjbUZuWlNVeVJrTlRVRjh5TXprMVptTm1NQzFsTURrNUxUUXlOV1l0WW1FNVpDMWtZelJrWVRKaE5tWTJOR1VtWkQxaUlUaFFlVlpKTlc1bldEQkxObTVrZUU1dmNXSXlWSFpFWmxSc2FWbFJlVVpNYW1adVlWTXhSMDVRTFdaaVpFbHJkRGhUYzE5U1luaEZkM0p6ZG5Wd1dtd21aajB3TVROSVdVSkdOVVZOVVZSS1RFRlRURXRHVmtGYVRVWlZWVlpGU2tFMVNsWlhKbU05SlRKR0ptWnNkV2xrUFRFbVlUMU1iMjl3UVhCd0puQTlKVFF3Wm14MWFXUjRKVEpHYkc5dmNDMXdZV2RsTFdOdmJuUmhhVzVsY2laNFBTVTNRaVV5TW5jbE1qSWxNMEVsTWpKVU1GSlVWVWg0ZWxsWGVHeGpNa3A1WVZkU2JscFROWHBoUjBaNVdsaEY0YVVsVWFGRmxWbHBLVGxjMWJsZEVRa3hPYlRWclpVVTFkbU5YU1hsV1NGcEZXbXhTYzJGV2JGSmxWVnBOWVcxYWRWbFdUWGhTTURWUlRGZGFhVnBGYkhKa1JHaFVZekU1VTFsdWFFWmtNMHA2Wkc1V2QxZHRlRGhOUkVWNlUwWnNRMUpxVmtsVU1EVlBWMFpLUlZkc1JUTldWWEJGVjJ4a1RGTldiM3BUTUU1T1YwWktSRlYzSlRORUpUTkVKVEl5SlRKREpUSXlhU1V5TWlVelFTVXlNamd6WldNMVlUWXlMVGcxTVdJdE5ETmtZeTFpWmpRM0xUWTFOalZrTVdFMVpUWXlPQ1V5TWlVM1JBJTNEJTNEIiwiciI6ZmFsc2V9LCJpIjp7ImkiOiI4M2VjNWE2Mi04NTFiLTQzZGMtYmY0Ny02NTY1ZDFhNWU2MjgifX0%3D)
- **Sección 1: Release Contents:** Referencia directa al documento estratégico de auditoría.
- **Sección 2: Pre-Release Actions:** Tareas técnicas y funcionales previas al despliegue.
- **Sección 3: On-Release Actions:** Pasos críticos a ejecutar durante la ventana de mantenimiento.
- **Sección 4: Post-Release Actions:** Acciones de verificación y cierre tras la liberación.

> [!TIP]
> Se contempla la posibilidad de migrar la gestión de pasos del Loop al mismo documento de **Release Management** para centralizar toda la información en un único punto. Actualmente, la operación se gestiona de forma coordinada entre ambos artefactos.

### 7.3. Estrategia y Ejecución del Despliegue
Para materializar el paso a Producción, se rige el proceso bajo una **Plantilla de Ejecución** que consolida las acciones antes, durante y después del despliegue:
*   **Notificación Estratégica:** Se comunica la fecha oficial de despliegue al cliente y al equipo de **Algoritmia** (Stakeholders estratégicos de apoyo en infraestructura y seguridad).
*   **Responsabilidad del PM:** El Project Manager debe supervisar que todos los puntos de control definidos en la plantilla se validen rigurosamente para garantizar el éxito.
*   **Pre-producción (Deployment Slot):** Coordinación estricta con **Josu Bartolomé** para desplegar inicialmente el código en el *deployment slot* de pre-producción (idealmente el día anterior).
*   **Pase a Producción (Swap):** El despliegue final se ejecuta mediante un **"Swap" de slots**, minimizando el tiempo de inactividad e impacto.
*   **Validación Post-Swap:** Se ejecuta el plan de testeo en producción acordado antes de habilitar formalmente el acceso al equipo de la planta (**Shopfloor**).

