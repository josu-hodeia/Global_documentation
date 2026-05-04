# Detalle de Transferencia: Bridgestone
[Header Ref]: Detalle de Transferencia
[Version]: V1.7
[Status]: Activo / En Revisión



## Introducción y Contexto Histórico: BME Platform
**BME Platform** (originalmente denominada **Buildapp** por Hodeia) es la solución tecnológica diseñada para orquestar la excelencia operativa de Bridgestone. 

### Origen y Escalamiento (2021)
El proyecto nació en **2021** como una iniciativa estratégica del departamento de **Mantenimiento** de Bridgestone. Se originó como un **piloto en la planta de Bilbao** y, tras validar su éxito inicial, el liderazgo y la gobernanza del proyecto se trasladaron a un **equipo global de Bridgestone**, escalando su impacto a nivel regional y corporativo.

### Evolución y Metodología BME
Comenzó con un **Proof of Concept (PoC)** centrado en el módulo de **DH (Defect Handling)**. Tras validar la viabilidad de la digitalización, la plataforma evolucionó para dar soporte a la metodología **BME**, integrando digitalmente los pilares fundamentales de la industria:
*   **AM** (Autonomous Maintenance)
*   **PM** (Planned Maintenance)
*   **HSE** (Health, Safety & Environment)
*   **E&T** (Education & Training)
*   **Organization**
*   **FI** (Focus Improvement)

#### Estrategia de Digitalización
La estrategia de digitalización se orientó en dos ejes:
1.  **Adaptación de módulos heredados:** Migración y ajuste de funcionalidades de la versión legacy de Buildapp.
2.  **Creación de nuevos módulos:** Desarrollos nativos alineados con la metodología específica de Bridgestone (BME).

La estabilización de los módulos heredados representó un reto técnico significativo que el equipo de desarrollo ha logrado superar con éxito, garantizando la robustez actual de la plataforma. La BME Platform actúa hoy como el "Sistema Operativo Industrial" que sostiene estos procesos en planta.

---

## BLOQUE I: Estrategia, Stakeholders y Finanzas

### 1. Gestión de Objetivos por Cliente (Roadmap Estratégico)
*   **Estado Actual:** 
    *   **Estabilidad vs. Backlog:** Aunque todas las herramientas se encuentran en un estado operativo **altamente estable**, existe un backlog acumulado para muchos de los módulos. Este volumen de backlog es una consecuencia directa de la decisión estratégica de priorizar el **blindaje técnico, la robustez y la seguridad** de la plataforma sobre el desarrollo funcional durante los últimos 18 meses.
    *   **Optimización de Rendimiento:** Asegurar una respuesta ágil y refinamiento de procesos.
    *   **Seguridad y Monitorización:** Implementación de sistemas de monitoreo y alertas proactivas, eliminación de vulnerabilidades y mejora de la seguridad de la plataforma.
    *   **Resiliencia Operativa:** Garantizar la estabilidad del sistema como "Industrial OS", dejando nuevas funcionalidades / módulos en un segundo plano hasta asegurar la calidad y robustez total de la plataforma.
    *   **Mantenibilidad:** Asegurar la mantenibilidad del código, documentación y eliminación de código legado buscando reducir la deuda técnica.
*   **Hitos Logrados:** 
    *   **Implementación del Daily Direction Settings (DDS):** Se ha consolidado el DDS como la evolución del sistema legacy **Run 2 Standard (R2S)**. Es un módulo transversal de alto impacto que persigue:
        *   **Visibilidad Ejecutiva:** Centraliza los KPIs críticos de todas las ubicaciones técnicas para el equipo de liderazgo.
        *   **Gestión de Desviaciones:** Integración con herramientas de análisis profundo y generación automática de **Planes de Acción** ante desviaciones de KPIs.
        *   **Control de Planta:** Proporciona una visión holística y en tiempo real del estado de la fábrica, facilitando la toma de decisiones estratégicas.
*   **Retos Pendientes:**
    *   **Configuración de Downtime (Transversal):** Implementar la configuración de Downtime por **Ubicación Técnica**. Este es un hito crítico y transversal que impacta directamente en la fiabilidad de los **KPIs** generados por múltiples procesos de la plataforma.
    *   **Cierre de Backlog Funcional:** Ejecución de las mejoras pendientes acumuladas durante la fase de blindaje técnico para alcanzar el 100% de los propósitos de negocio de Bridgestone.
    
*   **Hitos Venideros:**
    *   **Finalización de Blindaje Técnico:** Cierre definitivo de las iniciativas de seguridad y optimización de rendimiento.
        *   **Sub-hito 1: Eliminación de Código Legado:** Despliegue de las actualizaciones correspondientes a la depuración y eliminación de componentes de código legado para reducir la deuda técnica.
        *   **Sub-hito 2: Eliminación de Vulnerabilidades:** Ejecución del plan de despliegue para la eliminación de vulnerabilidades de seguridad detectadas.
    *   **Evolución (CIL):** Mejora de la experiencia de **mantenimiento autónomo**, flexibilizando la configuración de frecuencias de tareas y actualización de la lógica de cómo se sirven las tareas a los usuarios.
    *   **Replicación en Centerlining:** Extensión del nuevo core de configuración de frecuencias al módulo de Centerlining.
    *   **Optimización Run Route:** Desarrollo del módulo de optimización de rutas eficientes para la ejecución de tareas de CIL y Centerlining.
        *   *Estado:* Definición funcional cerrada; pendiente de confirmación del cliente para estimación y planificación.
        *   **Documentación de Especificaciones:** [Run Route (AM 5) - SharePoint](https://salesbridge.sharepoint.com/:f:/r/teams/BSEMIA-ETRegionalPillar/Shared%20Documents/1.%20Spec%20Development/01%20AM/Run%20Route%20%28AM%205%29?csf=1&web=1&e=ic4Mmk)

    *   **Automatización de Sincronía de Activos:** Implementación de una estrategia de **Single Source of Truth** para el árbol de activos y jerarquía de ubicaciones técnicas, reduciendo el mantenimiento manual actual.
    *   **Estrategia de Rotación de Secretos (Azure Logic App):** Implementación de un flujo para la gestión y rotación automatizada de secretos en **Azure Key Vault** (Bases de Datos, Storage Accounts, etc.). Actualmente se dispone de un **Proof of Concept (PoC)** desplegado en el entorno de **Calidad**. El desarrollo se encuentra en estado **On-Hold** a la espera de que el equipo de Bridgestone provea la **API Key de SendGrid** para el gobierno de notificaciones.
        *   **Guía de Diseño Técnica:** [Estrategia de Rotación (Logic Apps)](https://salesbridge.sharepoint.com/:w:/r/teams/BSEMIA-ETRegionalPillar/_layouts/15/Doc2.aspx?action=edit&sourcedoc=%7B0ef3f4a2-8ef0-47f0-95e0-599bd15186f9%7D&wdExp=TEAMS-TREATMENT&web=1)
        *   **Especificación Técnica de Sistema:** [SecretRotationSystem_v2.0.docx](https://salesbridge.sharepoint.com/:w:/r/teams/BSEMIA-ETRegionalPillar/_layouts/15/Doc.aspx?sourcedoc=%7B84EEA032-A350-41DA-B8C5-8F5FDEAB5178%7D&file=SecretRotationSystem_v2.0.docx&action=default&mobileredirect=true)


### 2. Gestión de Interesados (Stakeholders)
*   **Roles Clave:**
    *   **Pawel Mirowski (Product Owner):** Contacto principal y figura de máxima autoridad funcional. Determina las prioridades y marca el camino de las implementaciones funcionales.
    *   **Saioa Mielgo (Program Manager):** Encargada de la supervisión de procesos bajo estándares de calidad y seguridad, alinear con la estrategia global de Bridgestone.
*   **Mapa de Relaciones y Jerarquía:**
    *   **Liderazgo por Pilares:** Existen líderes regionales para cada pilar (Safety, AM, PM, etc.).
    *   **Liderazgo de Herramientas:** Cada herramienta cuenta con líderes regionales y locales en cada planta.
    *   **Validación:** Los líderes locales son la referencia principal para validar nuevos requerimientos o asegurar la alineación de propuestas con la metodología BME.
*   **Protocolo de Contacto:** Aunque el ecosistema de stakeholders es amplio, el flujo de comunicación debe centralizarse siempre a través de **Pawel Mirowski**, quien coordina al resto de equipos según sea necesario.


### 3. Gestión Financiera
*   **Modelo de Relación:** **Time & Materials (T&M)**. La facturación se basa en las horas de desarrollo imputadas.
*   **Estructura del Equipo:** El equipo está compuesto habitualmente por **4 Desarrolladores + 1 Tech Lead + 1 PM + 1 QA**.
*   **Nota sobre QA:** El rol de **Aida Fernández** (Quality Tester) es transversal a varios proyectos y **no se factura a Bridgestone**. Sus horas no deben incluirse en los reportes de facturación enviados al cliente.

---

## BLOQUE II: Metodología y Gestión de Equipo

### 4. Gestión de Proyectos (Metodología)
*   **Herramienta Principal:** **Azure DevOps** *(se espera en una fase futura migrar a Jira)*.
*   **Evolución Metodológica:**
    *   **Agile Standard (Legacy):** Inicialmente el proyecto seguía una metodología Agile estricta con sprints de 2 semanas y todas sus ceremonias.
    *   **Modelo Actual (Basado en Hitos):** Debido al alto nivel de incertidumbre de las actividades actuales, se ha transicionado a un seguimiento por **hitos en calendario**. Se utiliza una [Plantilla de Excel - Development Planning](https://salesbridge.sharepoint.com/:x:/r/teams/BSEMIA-ETRegionalPillar/Shared%20Documents/General/1.-%20BME%20Platform%20Development%20Team/Development%20Planning/Development%20Planning.xlsx?d=w60cb3cf9e0cd4599b5f6a25e7f57d2d3&csf=1&web=1&e=E73H5O) a modo de diagrama de *Gantt* para realizar el seguimiento de la planificación. El proceso establece que, una vez refinados los requerimientos y el *scope* funcional, el equipo de desarrollo aterriza el detalle y genera una estimación. A partir de ahí, se elabora un plan de ejecución en función de los recursos disponibles y se controla el avance basándose en esta plantilla.
*   **Rituales y Seguimiento:**
    *   **Daily Sync:** Sesión diaria con el equipo para seguimiento de estado, documentación de desviaciones y bloqueos, permitiendo anticipar cambios en el plan y comunicar ajustes en los compromisos.
    *   **Gestión del Flujo:** Existe una documentación específica sobre la gobernanza del ciclo de vida de desarrollo: [Estrategia de Gestión de Proyecto en DevOps](Estrategia_Gestion_DevOps.md).
*   **Rol del PM en la Gestión de Capacidad:**
    *   **Asignaciones Estrictas:** El PM asegura que la carga de trabajo no exceda los compromisos pactados.
    *   **Gestión de Imprevistos:** La organización del equipo contempla la asignación de desarrolladores con menor carga para absorber incidentes críticos sin impactar los hitos principales.



### 5. Gestión de Horas de Desarrollo
*   **Proceso de Imputación y Reporte:**
    *   **Herramienta:** Imputación de horas en la aplicación **Buildapp de Hodeia**: [Enlace a la App](https://demo.buildapp.software/).
    *   **Validación Semanal:** El responsable del handover (PM) debe validar semanalmente las horas cargadas por el equipo de desarrollo para asegurar la precisión del reporte.
    *   **Instrucciones de Reporte:** Buscar el fichero **Training_Reporte_Horas** en el directorio: [Enlace al Directorio](https://hodeiadigital153.sharepoint.com/:f:/s/InesdiTeam/IgADo4ITmNm2TqFWBNtqbfToAfyLI1rwXMnGHtNywPzV6W4?e=b0NGvK).
    *   **Reporte Mensual:** Envío de un reporte consolidado de horas a **Pawel Mirowski** con copia a **Saioa Mielgo** y **Lander Ramos** al finalizar cada mes.

### 6. Gestión de la Comunicación (Workshops & Meeting Minutes)
*   **Ritual Principal:** **Workshop Diario** con el cliente.
    *   **Objetivo:** Revisión de temas pendientes, seguimiento de hitos actuales y refinamiento de hitos futuros.
*   **Herramienta de Registro:** **Microsoft Loop**: [Registro Diario de Workshops (Loop)](https://loop.cloud.microsoft/p/eyJ3Ijp7InUiOiJodHRwczovL3NhbGVzYnJpZGdlLnNoYXJlcG9pbnQuY29tLz9uYXY9Y3owbE1rWW1aRDFpSVRoUWVWWkpOVzVuV0RCTE5tNWtlRTV2Y1dJeVZIWkVabFJzYVZsUmVVWk1hbVp1WVZNeFIwNVFMV1ppWkVscmREaFRjMTlTWW5oRmQzSnpkblZ3V213bVpqMHdNVE5JV1VKR05VaFBUazVZVWtSYVVUZFZTa1JhVjB0SldqTkxRMDFZVWtOVEptTTlKbVpzZFdsa1BURSUzRCIsInIiOmZhbHNlfSwicCI6eyJ1IjoiaHR0cHM6Ly9zYWxlc2JyaWRnZS5zaGFyZXBvaW50LmNvbS86Zmw6L3IvY29udGVudHN0b3JhZ2UvQ1NQXzIzOTVmY2YwLWUwOTktNDI1Zi1iYTlkLWRjNGRhMmE2ZjY0ZS9Eb2N1bWVudCUyMExpYnJhcnkvTG9vcEFwcERhdGEvVW50aXRsZWQlMjAxLmxvb3A%2FZD13MDM1MTA0MDdjYjMxNGZkYjk3MTFjNjMwNTgxZTIxYjAmY3NmPTEmd2ViPTEmbmF2PWN6MGxNa1pqYjI1MFpXNTBjM1J2Y21GblpTVXlSa05UVUY4eU16azFabU5tTUMxbE1EazVMVFF5TldZdFltRTVaQzFrWXpSa1lUSmhObVkyTkdVbVpEMWlJVGhRZVZaSk5XNW5XREJMTm01a2VFNXZjV0l5VkhaRVpsUnNhVmxSZVVaTWFtWnVZVk14UjA1UUxXWmlaRWxyZERoVGMxOVNZbmhGZDNKemRuVndXbXdtWmowd01UTklXVUpHTlVGSVFWSkpVVWROVDB3elRraGFUMFZQUjBkQ1RVSTBTVTVSSm1NOUpUSkdKbVpzZFdsa1BURW1ZVDFNYjI5d1FYQndKbkE5SlRRd1pteDFhV1I0SlRKR2JHOXZjQzF3WVdkbExXTnZiblJoYVc1bGNpWjRQU1UzUWlVeU1uY2xNaklsTTBFbE1qSlVNRkpVVlVoNGVsbFhlR3hqTWtwNVlWZFNibHBUTlhwaFIwWjVXbGhDZG1GWE5UQk1iVTUyWWxoNGFVbFVhRkZsVmxwS1RsYzFibGRFUWt4T2JUVnJaVVUxZG1OWFNYbFdTRnBGV214U2MyRldiRkpsVlZwTllXMWFkVmxXVFhoU01EVlJURmRhYVZwRmJISmtSR2hVWXpFNVUxbHVhRVprTTBwNlpHNVdkMWR0ZURoTlJFVjZVMFpzUTFKcVZrbFVNRFZQVjBaS1JWZHNSVE5XVlhCRlYyeGtURk5XYjNwVE1FNU9WMFpLUkZWM0pUTkVKVE5FSlRJeUpUSkRKVEl5YVNVeU1pVXpRU1V5TWprd04yVXlZalJoTFRNd1lqUXROR00xT0MwNU56RmtMVFpoWkdWaU5UUXlNREptWWlVeU1pVTNSQSUzRCUzRCIsInIiOmZhbHNlfSwiaSI6eyJpIjoiOTA3ZTJiNGEtMzBiNC00YzU4LTk3MWQtNmFkZWI1NDIwMmZiIn19).
    *   **Estructura:** Páginas organizadas por meses dentro de un espacio de trabajo en Loop.
*   **Contenido del Registro Diario:**
    *   **Participantes:** Control de asistencia.
    *   **Seguimiento de Incidencias/Alertas:** Registro de errores detectados y su evolución.
    *   **Follow-ups:** Estatus de las estrategias activas.
    *   **SNow (Service-Now):** Control de tickets creados en la plataforma oficial del cliente, incluyendo alineaciones necesarias con **Pawel Mirowski** o **Saioa**.
    *   **Alignments:** Log de hitos críticos y decisiones estratégicas tomadas durante la sesión.
*   **Transferencia:** El PM saliente dará instrucciones detalladas a **Fionna O'Connell** sobre la dinámica y mantenimiento de este espacio.

### 7. Gestión del Talento y Capacity Planning
*   **Composición del Equipo:**
    *   **Josu Bartolomé:** Tech Lead & Developer.
    *   **Fátima Azza:** Developer.
    *   **Adrian Aróstegi:** Developer.
    *   **Perla Martínez:** Developer.
*   **Gestión de Proyecto (PM):**
    *   **David Betancourth:** Project Manager (Saliente).
    *   **Fionna O'Connell:** Project Manager (Entrante).

---

## BLOQUE III: Gobernanza de Software y Calidad

### 8. Gobernanza de Calidad (Definition of Done - DoD)
*   **Gestión de Requerimientos y Especificaciones Funcionales:**
    *   **Spec Inicial:** Para desarrollos de gran envergadura, el cliente (**Pawel Mirowski**) provee una especificación inicial basada en su conocimiento del módulo y los procesos de planta.
    *   **Análisis y Viabilidad:** El Project Manager analiza esta especificación para validar su viabilidad funcional y técnica. Para garantizar el éxito de la transición, es fundamental que la PM (**Fionna O'Connell**) y el Tech Lead (**Josu Bartolomé**) trabajen de la mano a la hora de generar la definición funcional y dar certeza de la viabilidad de la solución propuesta.
    *   **Documento Detallado (Source of Truth):** El PM elabora un documento exhaustivo con todo el detalle funcional a implementar. Este documento debe tener un grado de detalle máximo para convertirse en la "Única Fuente de Verdad" (*Source of Truth*) de la entrega.
    *   **Prototipado y Detalle Técnico:** Siguiendo el estándar de iniciativas recientes (ej. *Run Route*), se deben adjuntar **Mockups o Prototipos** para una validación estricta. La especificación debe detallar:
        *   Longitud y restricciones de los campos (*Field length*).
        *   Validaciones funcionales a aplicar.
        *   Sistemas integrados afectados.
        *   Riesgos identificados (gestión de *assets*, integración, *performance*).
    *   **Aprobación y Estimación:** Una vez cerrado el documento, se busca la aprobación formal de **Pawel Mirowski**. Solo tras esta validación explícita se procede al *Technical Assessment* y a la estimación técnica de la entrega.
*   **Definition of Done (DoD):** Pawel Mirowski es la figura que determina y valida el cumplimiento de los criterios de aceptación (DoD) finales basándose en el *Source of Truth* acordado.

### 8.1. Estándares Arquitectónicos y de Calidad de Código
*   **Referencia Técnica:** **Josu Bartolomé** es la autoridad principal para la definición y validación de los estándares arquitectónicos de calidad.
*   **Separación Back/Front:** Todas las soluciones deben orientarse a una separación total entre *backend* y *frontend*. Aunque en casos concretos se pueda requerir una precarga desde el back por agilidad, la funcionalidad de navegación exige una separación estricta.
*   **Uso de APIs y Servicios:** Toda nueva funcionalidad debe desarrollarse y gestionarse exclusivamente mediante **APIs y servicios**, dejando totalmente obsoleto el uso de ficheros de operaciones (archivos *ops*).
*   **Test Unitarios (Coverage):** A día de hoy no se implementa la gestión de *coverage* mediante test unitarios, pero se mantiene como una iniciativa pendiente de implementar.
*   **Revisión de Código (PRs):** La gestión y revisión de Pull Requests se ejecuta desde DevOps, trabajando de manera integrada con la reciente iniciativa de **IA PR Reviewer** para optimizar la validación mediante Inteligencia Artificial.



### 9. Gestión de la Documentación
*   **Directorio de Especificaciones (Cliente):** [Spec Development - Teams](https://teams.microsoft.com/l/channel/19%3A16fae8ce03e643cf8da4fb4db82e90b0%40thread.tacv2/1.%20Spec%20Development?groupId=39abfd21-8117-4477-8590-1d6c7917ec52&tenantId=a1fdea56-3201-4d00-9b76-661338850557).
    *   **Estructura Jerárquica:** El cliente organiza las especificaciones de manera jerárquica por **Pilares**, y dentro de cada pilar por **Herramienta/Módulo** específica. Cada módulo contiene un directorio de `Documentación` con los tres tipos de ficheros:
        *   Análisis/Especificaciones Funcionales.
        *   Especificaciones Técnicas.
        *   Test Cases (Casos de Prueba).
*   **Plataforma de Almacenamiento:** **Acceso de SharePoint Principal (Administración del Ciclo de Vida de Desarrollo)**: [Enlace al Directorio General](https://salesbridge.sharepoint.com/:f:/r/teams/BSEMIA-ETRegionalPillar/Shared%20Documents/General?csf=1&web=1&e=TnM5kL). Desde aquí se accede a directorios estratégicos administrados tanto por BME Platform como por Infraestructura, Algoritmia y Sayoa Mialgo.
    *   **BME Platform Development Team:** Directorio nuclear para la operativa técnica. Contiene los siguientes subdirectorios de trabajo diario:
        *   `Agile/`: Información sobre alineamientos, *dailies* y *testing plans*.
        *   `Dev Team Estimations/`: Espacio donde el equipo de desarrollo sube la documentación de sus estimaciones específicas.
        *   `Development Planning and Follow Up/`: Documentos de planificación global de desarrollos, permitiendo estructurar los análisis en *In Progress* y *Closed*.
        *   `Governance/`: Documentación oficial de gobernanza del ciclo de vida de desarrollo.
        *   `KPIs/`: Directorio gestionado por el equipo de Algoritmia donde se almacenan los diferentes KPIs relativos a la plataforma.
        *   `Prototypes/`: Almacenamiento de las diferentes versiones de prototipos/mockups de las propuestas de desarrollo.
*   **Responsabilidades y Flujo:** 
    *   Los desarrolladores mantienen y actualizan la documentación tras finalizar cada asignación (**Directorio de Especificaciones (Cliente)**).
    *   **Control en DevOps:** Cada *User Story* en Azure DevOps cuenta con una estructura donde se informa si la entrega requiere actualización documental. En caso afirmativo, el desarrollador debe crear una tarea de documentación vinculada para garantizar la integridad del manual.



---

## BLOQUE IV: Operaciones, Monitorización y Soporte

### 10. Gestión de Incidencias (SLA & Soporte)
*   **Plataforma Oficial:** **Service-Now**.
*   **Estándares de Reporte:**
    *   **Idioma:** Las incidencias deben reportarse estrictamente en **castellano o inglés**.
    *   **Protocolo de Información Incompleta:** Si una incidencia carece de descripción, pasos de replicación o evidencias, se cambia el estado a **"On Hold - Waiting for Caller"**. El PM debe contactar al reportador para solicitar el detalle antes de procesarla.
*   **Rutina de Gestión:** 
    *   **Seguimiento Matutino:** Revisión proactiva a primera hora de nuevos tickets para evaluar su **criticidad y veracidad**.
    *   **Registro en Loop:** Los detalles iniciales se vuelcan al componente de **Microsoft Loop** previo al Workshop, incluyendo el link, análisis inicial y propuestas estratégicas.
    *   **Resolución en Workshop:** Discusión diaria con **Pawel Mirowski** y/o **Saioa Mielgo** para decidir prioridades.
*   **Resultados de la Alineación:** Tras el Workshop, una incidencia puede ser:
    *   Priorizada para asignación inmediata.
    *   Cerrada/Eliminada si no procede.
    *   Trasladada al **Backlog General** para su posterior planificación.
*   **Monitoreo (Dashboards):** Uso de dos paneles de control para seguimiento de carga (no asignadas vs. en curso).
*   **Estatus Actual del Backlog (16 Incidencias):** El volumen es bajo y se concentra principalmente en la actualización del **Árbol de Activos**  de plantas y problemas de sincronización de **SuccessFactorsF (Integración información usuarios de la plataforma)** debido a reglas del Azure WAF.

### 10.1. Observabilidad y Monitorización (Datadog)
Como herramienta estratégica para el seguimiento técnico y la resolución proactiva de errores, el equipo de desarrollo se apoya en **Datadog**. Sus usos operativos fundamentales son:
*   **Detección Temprana y Análisis de Logs:** Monitorización continua del log de trazas para identificar peticiones fallidas (*failed requests*). Esto permite al equipo actuar y corregir fallos técnicos silenciosos antes de que escalen a alertas críticas o provoquen pérdida de datos al usuario en planta.
*   **Análisis de Causa Raíz (RCA):** Investigación exhaustiva de incidentes para determinar con precisión cómo, por qué y cuándo se produjo un fallo en el ecosistema.
*   **Estabilidad y Rendimiento (Dashboards):** Seguimiento del rendimiento global a través de cuadros de mando que evalúan:
    *   El rendimiento y consumo del **App Service**.
    *   La estabilidad y carga de la **Base de Datos**.
    *   **Slow Queries:** Se detectan y reportan las consultas lentas a base de datos. Sin embargo, no todas son críticas ni requieren solución inmediata, ya que muchas son provocadas orgánicamente por selecciones de usuario de gran magnitud (ej. búsquedas con rangos de fechas muy amplios), donde el retardo de la query es un comportamiento asumido y esperado.
*   **Validación de Despliegues Estratégicos:** Se generan *dashboards* pre y post modificaciones críticas en el código o base de datos. Esto permite comparar empíricamente el rendimiento y adelantarnos a posibles inestabilidades tomando decisiones basadas en datos objetivos.



## BLOQUE V: Infraestructura, Datos y Accesos

### 11. Azure (Infraestructura y Cloud)
*   **Ecosistema:** Íntegramente alojado en **Microsoft Azure**.
*   **Recursos Principales:**
    *   **App Service:** Hosting de la plataforma.
    *   **Bases de Datos:** MySQL para transacciones y SQL para reporting.
    *   **Azure Data Factory (ADF):** Orquestación de flujos de datos.
    *   **Almacenamiento:** Blob Storage para archivos y evidencias.
    *   **Seguridad:** Azure Key Vault (gestión de secretos) y Microsoft WAF (protección web).

### 12. Gestión de Accesos y Permisos (IAM)
*   **Autenticación de Usuarios en BME Platform (SSO):**
    *   **Política Principal:** El acceso a la aplicación se rige estrictamente mediante **Single Sign-On (SSO)** de Bridgestone.
    *   **Redirección Automática:** La plataforma redirige automáticamente al flujo de SSO corporativo a todos aquellos usuarios activos que tengan informado un email oficial de Bridgestone en su perfil.
    *   **Excepciones (Login por Contraseña):** Únicamente se permite el acceso por credenciales manuales a:
        1. Usuarios estratégicos y técnicos (usados principalmente por el equipo de desarrollo).
        2. Un usuario Administrador Global (*Admin*) designado por cada planta.
        3. Excepciones puntuales solicitadas y aprobadas expresamente por el *Product Owner*.
*   **Gobernanza de Infraestructura:** Toda la infraestructura de Azure es gestionada por el **equipo de Infraestructura de Bridgestone**.
*   **Proceso de Solicitud (IT):** Cualquier permiso nuevo a nivel de recursos o arquitectura debe tramitarse mediante una **formal request** al equipo de IT del cliente.
*   **Entorno de Desarrollo:** Los desarrolladores operan desde una **Máquina Virtual (VM)** securizada y pre-configurada por Bridgestone.
*   **Acceso a Base de Datos:** Requiere conexión a través de la **VPN**. Existe una regla de firewall en las bases de datos que solo permite el tráfico de entrada desde la IP específica de la VPN de Hodeia.

### 13. Gestión de Base de Datos y Recursos
*   **Estrategia de Reporting:** Implementación de una **Base de Datos Réplica (MySQL)** que alimenta la base de datos de **Power BI (SQL)**.
*   **Optimización de Consultas:** El uso de la réplica descarga de trabajo al servidor transaccional, asegurando el rendimiento de la operación en planta.
*   **Backup:** Políticas gestionadas por el equipo de infra de Bridgestone conforme a sus estándares globales (**Algoritmia**).

### 14. Gobernanza de Datos (Local-Cloud Sync)
*   **Sincronización:** Uso de **Azure Data Factory** para mover datos entre MySQL y el entorno de reporting.
*   **Método Upsert:** Los pipelines críticos utilizan el método **Upsert** para una sincronización casi en tiempo real (por ID).
*   **Manejo de Grandes Volúmenes:** Estrategias específicas de carga incremental para módulos con alto volumen de datos para evitar latencias.

---

## BLOQUE VI: Mapa de Integraciones BME Platform

La plataforma actúa como un núcleo integrado en el ecosistema digital de Bridgestone. Estas son las conexiones críticas:

### 15. BME Reporting - Visualización de KPIs
*   **Función Principal:** El módulo **DDS (Daily Direction Setting)** de BME Platform renderiza los resultados y métricas de los KPIs industriales en función de los filtros aplicados en la plataforma.
*   **Método de Integración:** La conexión se establece consultando de manera directa una tabla de resultados de KPIs a través de la **REST API oficial de Databricks**. Las credenciales de lectura han sido suministradas por el equipo corporativo de Bridgestone.
*   **Protocolo de Gestión de Incidencias:** Cualquier ticket en **ServiceNow** sobre inconsistencia de datos debe someterse a una validación técnica previa. Tras confirmar que nuestra plataforma lee y renderiza los datos origen sin desviaciones de código, el ticket debe derivarse al *Resolver Group* **`EM-MF-SmartApps-Manuf DNA-Algoritmia-L2`**, asignándolo a **Micaela Sanchez** e incluyendo evidencia técnica del correcto comportamiento de lectura.

### 16. SuccessFactors (SSFF) - Source of Truth de Personal
*   **Función Principal:** Provisión automatizada de perfiles de usuario, departamentos y **Job Codes** (códigos de puesto). Actúa como la fuente oficial y única de información del personal.
*   **Método de Integración:** Sincronización mediante una interfaz de ejecución diaria (batch).
*   **Protocolo de Gestión de Incidencias:** Ante quejas sobre datos de usuarios o fallos de sincronización, se debe validar primero el *log* de actualizaciones (tablas de auditoría). Si el error reside en el paquete de datos origen, el ticket en **ServiceNow** debe derivarse al *Resolver Group* **`EM-BSHPM-BI-App_HR_L1`**, asignándolo a **Niharika Singh**.
*   **Reglas de Modificación Manual:** **No se debe alterar la información de usuarios manualmente** en la base de datos bajo ninguna petición (la interfaz diaria la sobreescribirá). Solo existen dos excepciones:
    1.  Creación de **usuarios externos** (aquellos que no provienen a través de la interfaz SSFF).
    2.  Resolución de incidencias técnicas específicas de identidad (ej: colisión de usuarios con el mismo email pero diferente ID de referencia provisto por SSFF).
*   **Dependencias y Riesgos:**
    *   El módulo **WDP (Work & Development Plan)** requiere que la lista estática de *Job Codes* internos coincida estrictamente con la enviada por SSFF.
*   **Auditoría y Monitoreo (Logs):** Para rastrear la información recibida y auditar fallos, se emplean dos tablas estratégicas:
    1.  **`log_cargar_usuarios`:** Registra cada transacción de la interfaz (*ID de carga*, paso final/punto de fallo, cantidad de usuarios válidos, fecha).
    2.  **`log_peticiones_ssff`:** Actúa como *Source of Truth* técnico. Vinculada por el *ID de carga*, el campo `data` contiene el array JSON crudo con toda la información enviada por SSFF en esa petición.
    *   *Nota:* Para facilitar la trazabilidad cruzada, el *ID de carga* y la *fecha de modificación* se registran también en el perfil final de cada usuario afectado.

### 17. Interfaz SAP PM (Plant Maintenance) - Gestión de Mantenimiento
*   **Función Principal:** BME Platform se integra con **SAP PM** a través del módulo de **Breakdown Eliminations (Gestión de Averías)**. Esto permite a los usuarios interactuar con el inventario y mantenimiento directamente desde la plataforma.
*   **Método de Integración:** La conexión se establece mediante peticiones a la **API oficial de SAP**.
*   **Capacidades y Flujos del Usuario:** A través de la API, el usuario tiene la posibilidad de ejecutar y reflejar las siguientes acciones en el sistema SAP:
    1.  **Consulta de Stock:** Verificación del inventario de repuestos en tiempo real.
    2.  **Generación de Work Orders:** Creación de órdenes de trabajo de mantenimiento asociadas a averías.
    3.  **Requisa y Devolución de Repuestos:** Ejecución de consumos o retorno de materiales al almacén.
    4.  **Cierre de Órdenes de Trabajo:** Clausura sincronizada de la orden en SAP.
    5.  **Master Data:** Sincronización y actualización de la base maestra del catálogo de repuestos.
*   **Flujo Operativo (Work Orders & Requisas):**
    *   El usuario consulta el stock del almacén y selecciona un repuesto en concreto.
    *   Si la avería (*Breakdown*) no tiene una *Work Order* asociada, la plataforma llama primero a la API para **generar la Work Order** enviando la información de la avería.
    *   Con la orden creada, se lanza la petición al *endpoint* de **requisa de repuestos**. Al quedar vinculados el *ID de avería* (BME) y el *ID de Work Order* (SAP), el usuario puede seguir ejecutando más requisas o devoluciones al almacén original.
    *   Al finalizar los trabajos, cuando el usuario **cierra la avería en BME Platform**, se ejecuta automáticamente una petición al *endpoint* de **cierre de Work Order en SAP**, garantizando que la avería y las requisas queden sincronizadas en ambos sistemas.
*   **Flujo Operativo (Master Data / Sincronización de Repuestos):**
    *   Cada vez que en el sistema SAP se **crea**, **modifica** (ej. cambio de descripción) o **elimina** un repuesto para una planta en concreto, se dispara un *trigger* interno en SAP.
    *   Este *trigger* lanza automáticamente una petición POST a un *endpoint* de **BME Platform**.
    *   BME Platform procesa la información y genera/actualiza la referencia de dicho repuesto para esa planta. Gracias a esta sincronización, el usuario siempre dispone del catálogo actualizado en BME para poder seleccionarlo y consultar su stock.
*   **Capacidades Desactivadas (Standby):**
    *   **Purchase Requisitions:** El desarrollo para generar "Solicitudes de Compra" hacia SAP (que utiliza este mismo flujo y referencia de Work Order) ya existe, pero actualmente la funcionalidad se encuentra **desactivada** en la plataforma por decisión de negocio.


## Bloque Final: Tareas Pendientes para Fionna O'Connell

Estas son las acciones inmediatas para asegurar el onboarding operativo de la nueva Project Manager:

1.  **Cuentas de Cliente:** Gestión de la creación de la cuenta corporativa de Bridgestone para Fionna.
2.  **Acceso a SharePoint:** Habilitar permisos de acceso a toda la jerarquía de documentación en el SharePoint de Bridgestone.
3.  **Acceso a Azure DevOps:** Configuración de Fionna en los proyectos de DevOps (Backlog y Repositorio) con los roles administrativos/gestión necesarios.
4.  **Consulta de Infraestructura:** Preguntar al equipo global de Bridgestone si es necesario dar acceso a Fionna a recursos específicos de infraestructura (Azure Portal, etc.).
5.  **Acceso VPN:** Solicitud de creación del perfil de acceso a la VPN corporativa para el desarrollador **Diego del Mazo**.


