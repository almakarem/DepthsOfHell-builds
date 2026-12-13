extends Node3D
# k49 scratch (not committed): close-up ortho shots centred on a bone, game camera angle. HCAM="clip@t@yaw@bone@size,..." HCAM_OUT=dir
var model: CharacterModel
func _ready() -> void:
	call_deferred("_run")
func _run() -> void:
	var sun := DirectionalLight3D.new(); sun.rotation_degrees = Vector3(-50, 30, 0); add_child(sun)
	var env := WorldEnvironment.new(); env.environment = Environment.new(); env.environment.ambient_light_color = Color(0.6, 0.6, 0.6); env.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; env.environment.background_mode = Environment.BG_COLOR; env.environment.background_color = Color(0.3, 0.28, 0.3); add_child(env)
	var e: Dictionary = MobModels.entry("olivier")
	model = CharacterModel.new(); add_child(model)
	model.setup(String(e.glb)); MobModels.dress(model, e); GuardianClips.add_to(model, "olivier"); MobModels.hold(model, e)
	var cam := Camera3D.new(); cam.projection = Camera3D.PROJECTION_ORTHOGONAL; cam.far = 200.0; cam.rotation_degrees = Vector3(-38, 45, 0); add_child(cam); cam.current = true
	var out := OS.get_environment("HCAM_OUT")
	var specs := OS.get_environment("HCAM").split(",", false)
	for k in specs.size():
		var p := specs[k].split("@")
		model.rotation_degrees = Vector3(0, 45.0 + float(p[2]), 0)
		model.anim.play(p[0], 0.0); model.anim.seek(float(p[1]), true); model.anim.speed_scale = 0.0
		for f in 6: await get_tree().process_frame
		model.anim.seek(float(p[1]), true)
		for f in 3: await get_tree().process_frame
		var sk := model.skeleton
		var c := (sk.global_transform * sk.get_bone_global_pose(sk.find_bone(p[3]))).origin
		cam.size = float(p[4]); cam.global_position = c + cam.global_basis.z * 30.0
		for f in 2: await get_tree().process_frame
		get_viewport().get_texture().get_image().save_png("%s/%02d_%s_%s_%s_%s.png" % [out, k, p[0].replace("olivier_", ""), p[1], p[2], p[3]])
		print("HCAM ", k)
	get_tree().quit()
