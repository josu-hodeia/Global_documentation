# Generación Reporte de Horas de Desarrollo de Bridgestone
[Header Ref]: Reporte de Horas
[Version]: V1.0
[Status]: Finalizado



## 1. Introducción
Esta guía detalla el proceso integral para la imputación, validación y reporte de las horas de desarrollo para el proyecto Bridgestone utilizando la herramienta **Buildapp de Hodeia**. El cumplimiento de este flujo es crítico para asegurar la facturación precisa del modelo **Time & Materials (T&M)**.

---

## 2. Acceso a la Herramienta
El equipo de desarrollo y el Project Manager utilizan la instancia interna de Hodeia:
- **URL**: [https://demo.buildapp.software/](https://demo.buildapp.software/)
- **Navegación Inicial**: En el menú lateral izquierdo, se encuentran las secciones principales de **Proyectos** y **Mi Resumen**.

---

## 3. Proceso para Desarrolladores

### 3.1. Inscripción en Proyectos
Antes de poder imputar horas, cada desarrollador debe estar adscrito al proyecto correspondiente:
1. Acceder al **Menú Lateral** -> **Proyectos**.
2. Localizar el proyecto de Bridgestone donde se participará.
3. Hacer clic en el proyecto para inscribirse. Una vez adscrito, el proyecto quedará habilitado para la carga de horas.

> [!NOTE]
> Vista del listado de proyectos y botón de inscripción.

![Listado Proyectos](Docs/images/Imputacion horas.jpg)
![Suscripción a Proyectos](Docs/images/Imputacion horas2.jpg)


### 3.2. Registro de Jornada (Imputación)
Una vez inscrito, el proyecto aparecerá en la sección de **Imputar Horas**:
1. Acceder a **Proyectos** en el menú lateral, click en el top bar menu **Imputar Horas**.
2. Desplegar secciones / proyectos / segmento / tarea donde imputar las horas
3. Los proyectos se encuentran agrupados por cliente (Bridgestone, Hodeia, etc.) y dentro de cada proyecto se encuentran las tareas (Análisis, Development o Testing).
4. El usuario debe introducir las horas dedicadas en cada semana / segmento cerciorándose de que el total de horas imputadas siempre sean 40 horas semanales.

> [!NOTE]
> Interfaz de imputación semanal mostrando los selectores de proyecto y segmentación por tareas.

![Imputación horas semanales](Docs/images/Imputacion horas3.jpg)

---

## 4. Gestión y Supervisión (Project Manager)

### 4.1. Configuración de Nuevos Proyectos/Hitos
En caso de requerir un nuevo hito o proyecto:
1. Ir al **Proyectos** ->**Menú Superior** -> **Nuevo proyecto**.
2. Asociarlo al cliente **Bridgestone**.
3. **Estructura Estándar:** Una vez creado el proyecto, dentro de su configuración, existe la posibilidad de crear subtareas. Normalmente se crean 3 subtareas de acuerdo al tipo de proyecto siguiendo la siguiente estructura:
    - **Análisis**
    - **Development**
    - **Testing**

> [!NOTE]
> Formulario de creación de proyecto con los campos de cliente y tareas.

![Configuración de nuevos proyectos](Docs/images/projectos1.jpg)
![Suscripción a Proyectos](Docs/images/projectos2.jpg)


### 4.2. Validación de Horas (Semanal/Mensual)
Fionna (PM) debe realizar el seguimiento para asegurar la integridad de las horas imputadas por el equipo:
1. Acceder al **Menú Lateral** -> **Mi Resumen**.
2. **Listado de Equipo:** Aquí aparecerán todos los desarrolladores bajo su responsabilidad directa.
3. **Validación:** Revisar que las horas coincidan con la carga de trabajo real, revisando vacaciones, festivos o bajas.
4. **Auto-Imputación (Crítico):** Como PM, Fionna debe imputar sus propias horas de gestión, ya que estas también son facturables al cliente.

> [!IMPORTANT]
> No omitir la validación de las horas del PM; de lo contrario, se perderá margen de facturación en la gestión del proyecto.

> [!NOTE]
> Vista "Mi Resumen" mostrando el listado de desarrolladores y estados de validación.

![Validación de horas mensuales](Docs/images/validacion1.jpg)
![Validación de horas semanales](Docs/images/validacion2.jpg)

---

## 5. Generación y Envío de Reporte al Cliente

### 5.1. Extracción de Datos
Al finalizar cada mes natural:
1. Acceder a la vista de **Generación de Reporte** mediante el siguiente enlace:
   [Reporte de Cliente - Buildapp](https://demo.buildapp.software/proyectos/reports/client_report.php?d1=20260301&d2=20260331&c=11)
2. **Personalización del Reporte:** Para generar el reporte de un mes específico, es necesario modificar los parámetros de la URL:
   *   `d1`: Fecha de inicio del mes (Formato: AAAAMMDD, ej: 20260401).
   *   `d2`: Fecha de fin del mes (Formato: AAAAMMDD, ej: 20260430).
3. El aplicativo generará un **PDF** consolidado en el navegador.
4. **Consolidación Manual:** Utilizar los datos del PDF para rellenar la plantilla oficial de **Excel de Bridgestone**.


> [!NOTE]
> Vista del reporte PDF generado con los parámetros de fecha configurados.
> [Ver ejemplo referencial en SharePoint](https://hodeiadigital153.sharepoint.com/:f:/s/InesdiTeam/IgCdXBvGFsNpQ7quyXCEVXbiAbU6RRMYsEbgeiedhO3dpzw?e=6AEuID)

![Reporte de horas mensuales](Docs/images/developmenthours.jpg)


### 5.2. Flujo de Comunicación
Una vez validado el Excel con Lander, se debe proceder al envío formal:
- **Destinatario Principal:** Pawel Mirowski.
- **En Copia (CC):** Saioa Mielgo y Lander Ramos.
- **Cuerpo del Mensaje:** "Hello Pawel, 

Find attached the report of development hours for January.

Regards,"

### 5.3. Archivo y Registro (Trazabilidad)
Una vez enviado el correo, es obligatorio guardar una copia del reporte (Excel) en el repositorio histórico de SharePoint para asegurar la trazabilidad:
*   **Manual de Procedimiento:** Todas las evidencias deben nombrarse siguiendo el patrón `[AÑO][MES]_Bridgestone_Hours_Report`.
*   **Link de Acceso**: [Repositorio de Reportes Mensuales - Bridgestone](https://hodeiadigital153.sharepoint.com/:f:/s/InesdiTeam/IgCdXBvGFsNpQ7quyXCEVXbiAbU6RRMYsEbgeiedhO3dpzw?e=iVXJV2)

