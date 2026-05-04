# Detalle de Transferencia - Beiersdorf - Documentación de Proyecto
[Header Ref]: Beiersdorf Digital Platform
[Version]: V1.0
[Author]: David Betancourth
[Status]: En Proceso de Cierre

## Introducción y Contexto Histórico
El proyecto de **Beiersdorf** nació como un piloto estratégico en la planta de **Argentona (Barcelona)**. La implementación inicial se centró exclusivamente en el módulo de **Tags (Gestión de Anomalías)**. Debido al éxito de la adopción y a la rapidez con la que se ejecutaron las adaptaciones técnicas, el equipo de Argentona decidió extender el uso de la plataforma al resto de los pilares operativos.

A lo largo de la trayectoria del proyecto (Buildapp en Beiersdorf), se han producido diversos cambios de liderazgo tanto a nivel local como global, consolidando hoy una estructura de gobernanza más centralizada.

### Evolución de Módulos y Alcance por Planta
Existe una relación estratégica y técnica muy estrecha con la fábrica de **Argentona**, núcleo original de la implementación y referente para el resto del grupo.

*   **Planta Argentona (Full Scope):** Dispone de todos los pilares habilitados: **AM, PM, Safety, Competence Management** y **CIL**.
*   **Resto de Plantas (Global Rollout):** Operan actualmente bajo el pilar de **AM (Autonomous Maintenance)**, centrando su actividad en los módulos de **Tagging** y **CIL**. Esta solución global se encuentra actualmente desplegada en un total de **13 plantas** del grupo.

#### Detalle de Módulos Clave:
*   **Competence Management:** Módulo crítico para la gestión de capacidades (antiguo **PD**). Se ha integrado con el sistema de formación **SCORM** para trazabilidad automatizada. Esta mejora está desarrollada pero **no habilitada en producción**, pendiente del "Green Light" de **Ayush Sharma**.
*   **CIL & Tagging:** Eje central de la operación global actual, con foco en notificaciones móviles y analítica de datos ("Raw Data").

---

## BLOQUE I: Estrategia, Stakeholders y Finanzas

### 1. Gestión de Objetivos por Cliente (Roadmap Estratégico)
*   **Estado Actual:**
    *   **CIL y Tagging:** Foco activo en el refinamiento del módulo CIL (event types, completion rates) y en la experiencia de usuario del Tagging (notificaciones) y pequeñas mejoras.
    *   **Estrategia de Datos:** Persiguiendo un modelo de "Raw Data" para empoderar al equipo de analítica de Beiersdorf en la generación de KPIs independientes.
*   **Hitos Logrados:**
    *   Consolidación del módulo de **CIL y Tagging** como herramienta global para todas las plantas de Beiersdorf.
    *   **Integración con SAP PM:** Sincronización del módulo de **Tagging con SAP PM** implementada con éxito para la planta de **Berlín**.
*   **Hitos Pendientes:**
    *   **Despliegue a producción** de la implementación de **notificaciones en asignación de Tags**.
    *   **Validación y despliegue a producción** del desarrollo de **CIL Event Types**.
    *   **Validación de estructura de datos** a consumir de la base de datos réplica y **despliegue del servidor** de base de datos réplica.
    *   **Escalado SAP:** Extender la integración de Tagging + SAP PM al resto de las plantas del despliegue global.
    *   **Upgrade PHP y Securización de Media:** Finalización del salto a **PHP 8.x** (liderado por **Carlos Simón**). Este hito habilitará el renderizado de archivos desde **Blob Storage mediante SAS Keys**, permitiendo transicionar los contenedores de un estado "Público Anónimo" a "Privado Securizado", replicando el modelo de blindaje de Bridgestone.

### 2. Gestión de Interesados Principales (Stakeholders)
*   **Contactos Clave:**
    *   **Ayush Sharma:** Project Manager. Dirige la estrategia de digitalización global de Beiersdorf.
    *   **Miguel Ángel García:** Continuous Improvement Manager de la planta de Argentona. Stakeholder estratégico con una relación muy estrecha con el equipo de desarrollo debido a su impulso de requerimientos específicos y mejoras directas para la planta matriz.
  


### 3. Gestión Financiera
*   **Modelo de Negocio:** Operativa basada en **pedidos cerrados** (precio fijo) asociados a requerimientos específicos.
*   **Proceso de Contratación:** Beiersdorf solicita una propuesta económica; Hodeia prepara la oferta y, tras la validación del cliente, se procede a la ejecución técnica.
*   **Estado del Presupuesto (Budget):**
    *   **Fondo Inicial:** Beiersdorf realizó un prepago de **100.000€** el año pasado.
    *   **Desglose de Consumo Actual:**
        *   **Integración SAP:** Inversión de **39.745€** (Ver [Excel de Control SAP](https://hodeiadigital153.sharepoint.com/:x:/s/InesdiTeam/IQCy4Mh2jkGmQrQxYwSaVBKPATlUc18rhq7vBSFmPkZS3MI?e=3cfa5S)).
        *   **Desarrollos CIL:** Inversión de **12.645€** (basada en 281 horas de esfuerzo) (Ver [Excel de Control Desarrollos en curso](https://hodeiadigital153.sharepoint.com/:x:/s/InesdiTeam/IQDQCz0AB7TgSqV-t3TPThm2AT8hvRtxWN8lEy7OkRJmdB8?e=ePCFbc)).
    *   **Saldo Remanente:** **47.610€** disponibles para los desarrollos activos y pequeñas mejoras en curso.

---

## BLOQUE II: Metodología y Gestión de Equipo

### 4. Gestión de Proyectos (Metodología)
*   **Herramienta Principal:** **Azure DevOps**. El proceso ejecutado es una réplica de la metodología implementada en Bridgestone, basada en un modelo de gestión por **hitos (milestones)**.
*   **Gobernanza del Ciclo de Vida:** Se sigue el estándar definido en el [PowerPoint de Gobernanza SDLC](https://hodeiadigital153.sharepoint.com/:p:/s/InesdiTeam/IQCL0nV1ojGZSpN33K8FWuAsARFc_R-9Q7GpK-MEXHIAvO8?e=XmPiwL).

#### 4.1. Actualización del Ciclo de Despliegue (DevOps Strategy)
Bajo el liderazgo técnico de **Josu Bartolomé**, se está ejecutando una modernización crítica del ciclo de despliegue para Beiersdorf:
*   **Migración de Repositorios:** Traslado del código fuente desde **GitHub (Hodeia)** a **Azure DevOps Repositories**, consolidando la gobernanza en el ecosistema del cliente.
*   **Pipelines de CI/CD:** Implementación de flujos de despliegue automatizados para los entornos de **Desarrollo, Calidad y Producción**.
*   **Sincronización Dual:** Establecimiento de una estrategia periódica para asegurar que el repositorio de Hodeia se mantenga actualizado respecto al de Beiersdorf.
*   **Documentación de Flujo:** Josu Bartolomé formalizará la documentación de estos procesos para garantizar la trazabilidad total de los pasos a producción.

#### 4.2. Gestión de Releases
Los despliegues a producción para Beiersdorf son ejecutados actualmente por **Asier Galindez**, bajo un protocolo técnico interno ya consolidado.

**Modelo de Gestión Operativa (Estandarización Bridgestone):**
Se recomienda formalizar y estructurar cada ciclo de release para asegurar un seguimiento efectivo y auditable de cada versión:

*   **1. Fase de Acuerdos (Planning):**
    *   Definición formal de las ventanas de mantenimiento y despliegue.
    *   **Protocolo de Notificación:** Identificación de las personas clave a las que se debe informar del inicio y fin del proceso.
    *   Aprobación del *scope* funcional de la release por parte del cliente.
*   **2. Acciones de Pre-release y Ejecución:**
    *   **Checklist Técnico:** Validación exhaustiva de archivos de configuración y ejecución de scripts de actualización de base de datos.
    *   **Gestión de Literales:** Asegurar la correcta actualización de las traducciones para la **versión mobile** antes de la promoción de código.
    *   Uso de los slots de pre-producción para la validación final del paquete de despliegue.
*   **3. Acciones Post-release y Monitorización:**
    *   **Seguimiento Activo:** Monitorización del rendimiento del servidor y detección de posibles regresiones tras el despliegue.
    *   **Comunicación de Cierre:** Notificación formal de éxito a los interesados una vez validada la estabilidad de la nueva versión en producción.

Este marco permitirá una transición fluida y un control riguroso sobre las actualizaciones de la plataforma, minimizando riesgos operativos.

**Estructura y Estado del Backlog (Azure Boards):**
![Backlog de Beiersdorf en Azure Boards](Docs/images/backlog_beiersdorf.jpg)

La gestión del backlog se segmenta por **Epics** operativos (AM, CM/Training, Kaizen). El estado de las iniciativas clave a fecha actual es:
*   **CIL - Global Access from Standard Catalogue:** Finalizado y cerrado (**Closed**).
*   **Tagging - Notification on Tag Assignment:** En fase de validación por el usuario (**UAT**).
*   **CIL - Event Type Developments:** En curso (**In Development**).
*   **Tagging - General Improvements:** En curso (**In Development**).
*   **Ideación y Soporte:** Epics de **Ideation** y **AM Support** activos para la captura de nuevas demandas.

### 5. Gestión del Talento y Equipo
*   **Asier Galindez:** Project Manager (Entrante) y responsable principal de las nuevas estrategias de digitalización para el grupo Beiersdorf.
*   **Carlos Simón:** Desarrollador, liderando los desarrollos actuales de **CIL**, el upgrade a **PHP 8.x** y la securización de **Blob Storage (SAS Keys)**.
*   **Josu Bartolomé:** Tech Lead y colaborador estratégico responsable de la infraestructura DevOps y la estrategia de migración.
*   **David Betancourth:** Project Manager (Saliente).

### 6. Rituales y Comunicación
*   **Alineación con el Cliente:** Se mantienen **reuniones semanales** con Ayush Sharma para el seguimiento de hitos y el refinamiento del backlog.
*   **Sincronización del Equipo:** Reuniones de seguimiento **bajo demanda** para revisar el estado de los entregables, coordinadas habitualmente a principio de semana o en momentos cercanos a las reuniones con el cliente.
*   **Previsión de Crecimiento:** Debido a la expectativa de aumento en la demanda por parte de Beiersdorf, se contempla la necesidad de incorporar más recursos en el futuro.

---

## BLOQUE III: Gobernanza de Software y Calidad

### 7. Gobernanza de Software y Flujo de Desarrollo
Se sigue un proceso estructurado para garantizar la alineación técnica y económica antes de cada desarrollo, replicando los estándares de calidad de la plataforma:

1.  **Especificación Inicial:** El equipo global de Beiersdorf genera una **Spec preliminar** con los requerimientos de negocio.
2.  **Análisis de Viabilidad:** El equipo de análisis de **Hodeia** evalúa la Spec para determinar su viabilidad y encaje técnico dentro del ecosistema Buildapp.
3.  **Propuesta Funcional y Económica:** Hodeia elabora una propuesta formal detallando el alcance funcional y el esfuerzo económico requerido.
4.  **Aprobación y Cierre de Alcance:** Tras la validación del cliente y el acuerdo sobre el presupuesto, se cierra el *Scope* del desarrollo.
5.  **Ejecución y Validación:**
    *   Se identifica explícitamente a la **persona responsable de la validación** (UAT) por parte del cliente.
    *   Se inicia la fase de desarrollo manteniendo un **seguimiento continuo** con los interesados para asegurar el cumplimiento de las expectativas.

**Matiz Estratégico:** Aunque actualmente el foco es la **digitalización global** liderada por la corporación, históricamente se han gestionado pedidos ágiles provenientes de la planta de **Argentona** para el refinamiento de funcionalidades ya operativas.

### 8. Gestión de la Documentación
*   **Fuente de Verdad de Procesos:** Se rige por el estándar definido en el [PowerPoint de Gobernanza SDLC](https://hodeiadigital153.sharepoint.com/:p:/s/InesdiTeam/IQCL0nV1ojGZSpN33K8FWuAsARFc_R-9Q7GpK-MEXHIAvO8?e=XmPiwL).
*   **Almacenamiento de Especificaciones:** Las definiciones funcionales y técnicas se centralizan en el SharePoint de Hodeia, dentro del directorio de proyecto de Beiersdorf.
*   **Responsabilidad:** Los desarrolladores son responsables de actualizar la documentación técnica tras cada release crítico, asegurando que el manual de usuario refleje las últimas mejoras (ej. CIL Event Types).

#### 8.1. Estructura de Directorios (SharePoint)
El repositorio documental en SharePoint (`Documents > General > Clientes > BE`) se organiza de la siguiente manera:
*   **Alignments:** Carpeta destinada a los alineamientos de desarrollos pendientes que requieren refinamiento o acuerdos estratégicos con el cliente.
*   **Development hours:** Contiene los ficheros de seguimiento de esfuerzos (horas) imputados según el presupuesto (*budget*) acordado con Beiersdorf.
*   **Development Planning Follow Up:** Incluye el Excel en formato **Gantt** para el seguimiento riguroso de las entregas y los compromisos de release actuales.
*   **Development Team:** Repositorio de información sobre el equipo, destacando el manual de gobernanza del ciclo de vida de desarrollo.
*   **Presupuestos:** Archivo histórico y activo de las propuestas funcionales y económicas gestionadas con el cliente.

#### 8.2. Ciclo de Vida del Requerimiento
Para garantizar la trazabilidad total, se debe seguir el siguiente flujo operativo tras cada interacción con el cliente:
1.  **Cierre de Alineamiento:** Una vez acordado un requerimiento técnico en la carpeta `Alignments`.
2.  **Formalización Financiera:** Se genera y guarda la propuesta en `Presupuestos` con todo el detalle funcional y económico.
3.  **Activación Técnica:** Los requerimientos estructurados se trasladan a **Azure DevOps** para el seguimiento operativo del desarrollo.
4.  **Seguimiento de Planificación:** Se actualiza el Gantt en `Development Planning Follow Up` para reflejar el nuevo compromiso de entrega y asegurar la visibilidad del roadmap.

---

## BLOQUE IV: Operaciones, Monitorización y Soporte

### 9. Estrategia de Soporte y Gestión de Incidencias
Actualmente no existe una estrategia de soporte formalmente acordada y documentada para Beiersdorf. Se recomienda establecer un marco sólido que garantice una gestión trazable y ágil.

**Modelo de Soporte Propuesto:**
*   **Canal Centralizado:** Uso de un **Epic específico de Soporte** en Azure DevOps.
*   **Registro de Incidencias:** Toda incidencia debe reportarse como una **Feature** o *User Story* vinculada al área funcional impactada.
*   **Estándar de Documentación:** Para facilitar la resolución, el reporte debe contener obligatoriamente:
    *   Descripción clara del comportamiento esperado vs. observado.
    *   Evidencia técnica (capturas, mensajes de error).
    *   Pasos detallados para la replicación del error.
*   **Protocolo de Notificación:** Tras el registro en DevOps, se informará vía **email**.
    *   **Escalado y Seguimiento:** Incluir siempre en copia (CC) a **Asier Galindez** y **Carlos Simón** para asegurar la visibilidad técnica y de gestión.

Este marco busca profesionalizar la atención al cliente y asegurar que el estado de los entregables y correcciones sea auditable en todo momento.
 
#### 9.1. Observabilidad y Monitorización
A diferencia de otros proyectos, actualmente no se dispone de una plataforma de monitorización avanzada (ej. Datadog) para Beiersdorf.

*   **Análisis de Causa Raíz (RCA):** El diagnóstico técnico se basa en la revisión de los **logs del servidor**.
*   **Acceso a Logs (Kudu):** Las trazas de errores y logs operativos se consultan a través de la consola SCM (**Kudu**) del App Service.
    *   **Portal de Gestión:** [Consola SCM Beiersdorf](https://demobma.scm.azurewebsites.net/)
*   **Protocolo Operativo:** Ante incidencias que requieran un análisis profundo, el perfil técnico asignado deberá acceder a este portal para la extracción y evaluación de las evidencias registradas por el servidor.

---

## BLOQUE V: Infraestructura, Datos y Accesos

### 10. Azure (Infraestructura y Cloud)
*   **Ecosistema:** Íntegramente alojado en **Microsoft Azure**, dimensionado para dar cobertura al despliegue global de 13 plantas.
*   **Recursos Principales:**
    *   **App Service:** Hosting central de la plataforma Buildapp sobre Linux.
        *   **Deployment Slots:** Uso estratégico de slots para asegurar la continuidad del servicio:
            *   *Entorno de Calidad:* Slot dedicado para la **validación de desarrollos** previos al paso a QA.
            *   *Entorno de Producción:* Slot de **Pre-producción** para el staging final antes de la promoción de código.
        *   **Configuración Crítica de Nginx:** Implementación de una configuración personalizada de Nginx (vital para la correcta ejecución de PHP 8 en App Service Linux). Esta configuración se inyecta mediante el **Startup Command** de la plataforma Azure. (Referencia técnica: [Configure Nginx for PHP 8 Linux App Service](https://techcommunity.microsoft.com/blog/appsonazureblog/configure-nginx-for-php-8-linux-azure-app-service/3069373)).
    *   **Bases de Datos:** MySQL para la capa transaccional y operativa.
    *   **Almacenamiento:** Blob Storage para la gestión de evidencias y archivos multimedia de planta.

### 11. Gestión de Accesos y Permisos (IAM)
*   **Administración:** La gestión y administración de todos los activos de infraestructura (Entornos, Servidores y Accesos) es responsabilidad exclusiva de **Hodeia**.
*   **Gobernanza:** Administración centralizada de permisos y roles para garantizar la seguridad y el cumplimiento de las políticas de acceso corporativas.
*   **Política de Autenticación:** 
    *   **Estado Actual:** Los usuarios se autentican actualmente mediante **Usuario y Contraseña**.
    *   **Estrategia Futura (SSO):** Se proyecta la implementación de **Single Sign-On (SSO)** para alinear la plataforma con los estándares de seguridad corporativa de Beiersdorf.
    *   **Referencia Técnica:** Para esta implementación, se recomienda la colaboración con los equipos de **Bridgestone/Unilever**, aprovechando el conocimiento y la infraestructura ya desplegada para estos clientes en el ecosistema Hodeia.
*   **Acceso Remoto (VPN):** A diferencia de otros proyectos industriales, el acceso a los entornos de Beiersdorf **no requiere el uso de VPN dedicada**. El acceso está securizado mediante políticas de IP y credenciales de Azure AD / Aplicación.

### 12. Gestión de Base de Datos y Recursos
*   **Estrategia de Reporting:** Implementación de una **Base de Datos Réplica (MySQL)** dedicada exclusivamente a tareas analíticas.
*   **Optimización de Rendimiento:** El uso de esta réplica permite descargar de trabajo al servidor transaccional, asegurando que el consumo de datos para KPIs no impacte en la operativa crítica de las plantas.
*   **Vistas de Datos:** Exposición de **Raw Data consolidado** en áreas clave (CIL y Tagging) para el empoderamiento analítico del cliente.
*   **Hoja de Ruta (Milestone):** Tras la validación de la estructura de datos por parte del equipo de Beiersdorf, se ejecutará el **despliegue en producción del servidor de Base de Datos Réplica**, consolidando esta infraestructura como la fuente oficial para la generación de reportes externos.

---

## BLOQUE VI: Mapa de Integraciones

### 13. Ecosistema de Integraciones
El ecosistema de Beiersdorf está evolucionando hacia una mayor interconectividad con los sistemas corporativos:

*   **SAP PM (Mantenimiento):** Integración bidireccional avanzada, operativa actualmente para la planta de **Berlín** con visión de escalado global:
    *   **Gestión de Tags:** Integrado en el módulo de Tagging, permite al usuario elegir si una anomalía debe generar una **Notificación o Work Order** en SAP PM.
    *   **Trazabilidad y QR:** Una vez que SAP procesa la notificación y genera la Work Order, Buildapp recibe el ID y **renderiza automáticamente un código QR** en la ficha del Tag. Este QR permite al operario localizar la orden en SAP de manera inmediata para la **requisa de repuestos**.
    *   **Cierre Sincronizado:** La interfaz permite reportar el cierre de la Work Order a estado **TECO** (Cierre Técnico) en SAP directamente desde la plataforma.
    *   **Sincronización de Activos:** Interfaz activa para la recepción de cambios en la **jerarquía de ubicaciones técnicas**, asegurando que Buildapp refleje fielmente las altas y bajas realizadas en el maestro de SAP.

*   **SCORM:** Integración técnica avanzada para la gestión de formación digital, vinculada al módulo de **Competence Management**:
    *   **Funcionalidad:** Permite la **importación y renderizado** de contenidos formativos bajo estándar SCORM directamente desde la plataforma.
    *   **Registro Automático:** El sistema monitoriza el progreso del usuario y registra automáticamente el hito de **Completion** (finalización) en la base de datos al concluir la formación.
    *   **Estado Actual:** Esta capacidad está totalmente desarrollada pero **no habilitada aún en producción** para las plantas del grupo, a la espera del despliegue estratégico.


