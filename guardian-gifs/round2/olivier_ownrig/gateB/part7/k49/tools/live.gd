extends Node3D
# k49 scratch (not committed): live playback (springs/PropClipSync running, run with --fixed-fps 60), frames t0..t1 centred on a bone. LIVE="clip@t0@t1@yaw@bone@size@step" LIVE_OUT=dir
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
	var out := OS.get_environment("LIVE_OUT")
	var specs := OS.get_environment("LIVE").split(",", false)
	for k in specs.size():
		var p := specs[k].split("@")
		var t0 := float(p[1]); var t1 := float(p[2]); var step := int(p[6]) if p.size() > 6 else 1
		model.rotation_degrees = Vector3(0, 45.0 + float(p[3]), 0)
		var idle := "olivier_idle"
		model.anim.play(idle); model.anim.speed_scale = 1.0
		for f in 60: await get_tree().process_frame
		model.anim.play(p[0], 0.1)
		var sk := model.skeleton
		var c0 := (sk.global_transform * sk.get_bone_global_pose(sk.find_bone(p[4]))).origin
		cam.size = float(p[5])
		var n := 0
		while model.anim.current_animation == p[0] and model.anim.current_animation_position < t1:
			await get_tree().process_frame
			var tt := model.anim.current_animation_position
			if tt >= t0:
				if n % step == 0:
					var c := (sk.global_transform * sk.get_bone_global_pose(sk.find_bone(p[4]))).origin
					cam.global_position = c + cam.global_basis.z * 30.0
					await RenderingServer.frame_post_draw
					get_viewport().get_texture().get_image().save_png("%s/%02d_%s_%s_%.3f.png" % [out, k, p[0].replace("olivier_", ""), p[3], tt])
				n += 1
		print("LIVE ", k, " frames ", n)
	get_tree().quit()
