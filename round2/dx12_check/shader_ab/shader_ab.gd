extends Node3D
## Dev tool (W3 round dx12, copied into tools/dx_check/ for the run only): each drop / Dawn Arc / Sun Sigil
## shader drawn twice side by side on a grey ground, the old code (HEAD: no source_color, no fog_disabled,
## its default colours) on the left and the new one (as the game makes it) on the right, so OpenGL can be
## checked pixel for pixel. --out=FILE.png
const OLD_STRIP := [[" : source_color", ""], [", fog_disabled", ""]]

func _arg(prefix: String, default := "") -> String:
	for a in OS.get_cmdline_user_args():
		if a.begins_with(prefix):
			return a.trim_prefix(prefix)
	return default

func _old(code: String) -> String:
	for p in OLD_STRIP:
		code = code.replace(p[0], p[1])
	return code

func _quad(code: String, pos: Vector3, params: Dictionary) -> void:
	var sh := Shader.new()
	sh.code = code
	var mat := ShaderMaterial.new()
	mat.shader = sh
	for k in params:
		mat.set_shader_parameter(k, params[k])
	var m := MeshInstance3D.new()
	var q := QuadMesh.new()
	q.size = Vector2(1.0, 1.0)
	m.mesh = q
	m.material_override = mat
	add_child(m)
	m.position = pos

func _ready() -> void:
	var env := WorldEnvironment.new()
	env.environment = Environment.new()
	env.environment.background_mode = Environment.BG_COLOR
	env.environment.background_color = Color(0.32, 0.3, 0.33)
	Lighting.match_renderer(env.environment)
	if Lighting.rd():
		env.environment.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	add_child(env)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	add_child(cam)
	# rows: [name, new code, old code, new params]
	var wave_new := GideonFx.WAVE_SHADER.replace("shadows_disabled;", "shadows_disabled, fog_disabled;") \
		.replace("uniform vec3 gold = ", "uniform vec3 gold : source_color = ") \
		.replace("uniform vec3 amber = ", "uniform vec3 amber : source_color = ") \
		.replace("uniform float fade = 1.0;", "uniform float fade = 1.0;\nuniform float gain = 1.0;") \
		.replace("ALBEDO = mix(amber, gold, clamp(hot, 0.0, 1.0));", "ALBEDO = mix(amber, gold, clamp(hot, 0.0, 1.0)) * gain;")
	var rows := [
		["ray", BossGemFx.RAY_SHADER, {"gain": BossGemFx.fp_gain("ray"), "core": BossGemFx.RAY_CORE, "rim": BossGemFx.RAY_RIM}, {}],
		["gleam", DawnArc.GLEAM_SHADER, {"gain": BossGemFx.fp_gain("gleam"), "core": Color(1.0, 0.84, 0.46), "rim": Color(0.92, 0.55, 0.14), "half_h": 0.5, "k": 0.6, "run": 0.5}, {"half_h": 0.5, "k": 0.6, "run": 0.5}],
		["ribbon", DawnArc.Ribbon.SHADER, {"gain": BossGemFx.fp_gain("ribbon"), "body": Color(0.80, 0.38, 0.08), "edge": Color(1.0, 0.70, 0.24), "top": 100.0}, {"top": 100.0}],
		["wave", wave_new, {"gain": BossGemFx.fp_gain("wave"), "gold": Color(1.0, 0.68, 0.24), "amber": Color(0.78, 0.36, 0.07)}, {}],
	]
	var n := rows.size()
	cam.size = 1.25 * n
	cam.position = Vector3(0, -(n - 1) * 0.625, 5)
	for i in n:
		var r: Array = rows[i]
		var y := -i * 1.25
		var old_code: String = GideonFx.WAVE_SHADER if r[0] == "wave" else _old(r[1])
		_quad(old_code, Vector3(-0.6, y, 0), r[3])
		_quad(r[1], Vector3(0.6, y, 0), r[2])
	await get_tree().process_frame
	await get_tree().process_frame
	await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	img.save_png(_arg("--out=", "user://shader_ab.png"))
	print("SHADER_AB saved %s %s rows=%d rd=%s" % [_arg("--out="), str(img.get_size()), n, Lighting.rd()])
	get_tree().quit()
