
/*
CIL completion (Adherence) (%)
CIL duration (min)
Number of New Tags
Number of Open Tags
Tag Closure Rate(%)
Tag Closure Duration (days)
Number of employees raising tags
Ratio of Tags closed by operator (%)
*/
/*
L
I
E
R
*/

SELECT 
    s.id_fabrica factory_id,
    f.de_factory factory_name,
    s.id_standar task_id,
    s.de_descripcion AS task_description,
    s.machine_zone,
    s.fl_marcha fl_machine_status,
    s.fl_critico fl_critical,
    t.fecha_inicio task_stat_date,
    CASE
        WHEN t.id_tarea = 'L' THEN 'Cleaning'
        WHEN t.id_tarea = 'I' THEN 'Inspection'
        WHEN t.id_tarea = 'E' THEN 'Lubrication'
        WHEN t.id_tarea = 'R' THEN 'Re-adjustment'
    END task_type,
    CASE
        WHEN
            tipo_frecuencia = 'hour'
                AND frecuencia IS NOT NULL
                AND frecuencia_fija IS NULL
        THEN
            'Hour - Once every X hours'
        WHEN
            tipo_frecuencia = 'hour'
                AND frecuencia IS NULL
                AND frecuencia_fija IS NOT NULL
        THEN
            'Hour - Every day at the chosen hour'
        WHEN
            tipo_frecuencia = 'shift'
                AND frecuencia_fija IS NOT NULL
        THEN
            'Shift - Everyday at the chosen shift'
        WHEN
            tipo_frecuencia = 'day'
                AND frecuencia IS NOT NULL
                AND frecuencia_fija IS NULL
        THEN
            'Day - Once every X days'
        WHEN
            tipo_frecuencia = 'day'
                AND frecuencia IS NULL
                AND frecuencia_fija IS NOT NULL
        THEN
            'Day - Every month at the chosen day'
        WHEN
            tipo_frecuencia = 'day of the week'
                AND frecuencia_fija IS NOT NULL
        THEN
            'Day of the week - On selected days and selected shift'
        WHEN
            tipo_frecuencia = 'week'
                AND frecuencia IS NOT NULL
        THEN
            'Week - Every X weeks'
        WHEN
            tipo_frecuencia = 'month'
                AND frecuencia IS NOT NULL
                AND frecuencia_fija IS NULL
        THEN
            'Month - Once every X months'
        WHEN
            tipo_frecuencia = 'month'
                AND frecuencia IS NULL
                AND frecuencia_fija IS NOT NULL
        THEN
            'Month - Every year at the chosen month'
        ELSE 'Non defined frequency'
    END AS frequency_type,
    CASE
        WHEN t.frecuencia IS NULL THEN REPLACE(t.frecuencia_fija, ' ', '')
        ELSE REPLACE(t.frecuencia, ' ', '')
    END AS frequency_value,
    nm_duracion AS task_duration,
    s.fe_creado task_creation_date,
    dep.id_asset AS section_id,
    dep.de_asset AS section_name,
    line.id_asset AS line_id,
    line.de_asset AS line_name,
    machine.id_asset AS machine_id,
    machine.de_asset AS machine_name,
    c.fl_estado task_status_id,
    CASE
        WHEN c.fl_estado = 1 THEN 'Done'
        WHEN c.fl_estado = 0 THEN 'Planned'
        WHEN c.fl_estado = - 1 THEN 'Overdue'
        WHEN c.fl_estado = 2 THEN 'Downtime'
    END task_status_description,
    fe_hora_programado task_schedule_datetime,
    fe_realizado task_completion_datetime,
    useCompletion.id_usuario as completion_user_id,
    useCompletion.id_acceso as completon_user_acces_name
FROM
    bui_standars s
        LEFT JOIN
    bui_standar_tareas t ON s.id_standar = t.id_standar
        LEFT JOIN
    bui_standar_calendar c ON s.id_standar = c.id_standar
        AND t.id_tarea = c.id_tipo_tarea
        LEFT JOIN
    bui_factory f ON s.id_fabrica = f.id_factory
        LEFT JOIN
    bui_machine m ON s.id_maquina = m.id_maquina
        LEFT JOIN
    bui_line l ON m.id_linea = l.id_linea
        LEFT JOIN
    bui_cmms_asset a ON a.id_asset = s.id_asset
        LEFT JOIN
    bui_cmms_asset dep ON LEFT(a.hash_asset, 8) = dep.hash_asset
        AND LENGTH(dep.hash_asset) = 8
        LEFT JOIN
    bui_cmms_asset line ON LEFT(a.hash_asset, 12) = line.hash_asset
        AND LENGTH(line.hash_asset) = 12
        LEFT JOIN
    bui_cmms_asset machine ON LEFT(a.hash_asset, 16) = machine.hash_asset
        AND LENGTH(machine.hash_asset) = 16
        LEFT JOIN
    bui_cmms_asset machineCalendar ON machineCalendar.id_asset = c.id_asset_maquina
		left join
	bui_user useCompletion on c.id_usuario = useCompletion.id_usuario
WHERE
    s.fl_eliminado = 0
        #AND YEAR(fe_hora_programado) = 2025
        AND LENGTH(machineCalendar.hash_asset) = 16
        AND machineCalendar.id_asset != s.id_asset
        AND c.fl_estado = 1

