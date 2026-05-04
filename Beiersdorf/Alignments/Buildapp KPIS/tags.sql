

select * from bui_tag limit 1;

SELECT
	#distinct t.id_tag
	t.*
    /*
	t.id_fabrica factory_id,
     f.de_factory factory_name,
    t.id_tag,
    t.fe_creado tag_creation_date,
    t.fe_realizado tag_closure_date,
    #ta.id_asset,
    dep.id_asset AS section_id,
    dep.de_asset AS section_name,
    line.id_asset AS line_id,
    line.de_asset AS line_name,
    machine.id_asset AS machine_id,
    machine.de_asset AS machine_name,
    t.fl_estado as tag_status,
     case
		when t.fl_estado = 1 then 'Rejected'
        when t.fl_estado = 2 then 'Created'
        when t.fl_estado = 3 then 'Assigned'
        when t.fl_estado = 4 then 'Check'
        when t.fl_estado = 5 then 'Redo'
        when t.fl_estado = 6 then 'Completed'
        when t.fl_estado = 7 then 'Pending to add info'
    end tag_status_description,
    t.id_usuario_detectado tag_dection_user_id,
    userDetected.id_acceso as tag_dection_user_acces_name,
    t.id_usuario_responsable,
    userAssigned.id_acceso as tag_responsible_user_acces_name
    */
FROM
    bui_tag t
    left join bui_tag_assets_niveles ta on t.id_tag = ta.id_tag
    LEFT JOIN bui_factory f ON t.id_fabrica = f.id_factory
    LEFT JOIN bui_cmms_asset a ON a.id_asset = ta.id_asset
	LEFT JOIN bui_cmms_asset dep ON LEFT(a.hash_asset, 8) = dep.hash_asset AND LENGTH(dep.hash_asset) = 8
	/*LEFT JOIN bui_cmms_asset line ON LEFT(a.hash_asset, 12) = line.hash_asset AND LENGTH(line.hash_asset) = 12
	/*LEFT JOIN bui_cmms_asset machine ON LEFT(a.hash_asset, 16) = machine.hash_asset AND LENGTH(machine.hash_asset) = 16
    LEFT JOIN bui_user userDetected on t.id_usuario_detectado = userDetected.id_usuario
    LEFT JOIN bui_user userAssigned on t.id_usuario_responsable = userAssigned.id_usuario
    */
WHERE
	t.fl_eliminado = 0
    #and dep.fl_eliminado = 0
;