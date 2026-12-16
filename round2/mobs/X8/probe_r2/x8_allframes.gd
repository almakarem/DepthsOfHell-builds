extends SceneTree
# (scratch, not committed) X8 bone probe re-run: probe_x8.gd's method (the game's own_clips strip inlined on the
# x8_tripo.glb skeleton) at EVERY 60 fps frame and for EVERY bone, twice: "game" = stripped as own_clips strips
# (scale tracks and position tracks except hips/root removed), "full" = every track kept (to tell strip losses
# from import losses). godot --headless --path . --script res://tools/probe/x8_allframes.gd -- <out.json>


func _init() -> void:
	var out := OS.get_cmdline_user_args()[0]
	var body: Node = (load("res://assets/characters/mobs/x8/x8_tripo.glb") as PackedScene).instantiate()
	root.add_child(body)
	var sk: Skeleton3D = body.find_children("*", "Skeleton3D", true, false)[0]
	var scene: Node = (load("res://assets/characters/mobs/x8/x8_clips.glb") as PackedScene).instantiate()
	var ap: AnimationPlayer = scene.find_child("AnimationPlayer", true, false)
	var src: Skeleton3D = scene.find_child("Skeleton3D", true, false)
	var rest_deg := 0.0
	var rest_cm := 0.0
	for b in sk.get_bone_count():
		var sb := src.find_bone(sk.get_bone_name(b))
		if sb < 0:
			print("PROBE_MISSING_BONE ", sk.get_bone_name(b))
			continue
		rest_deg = maxf(rest_deg, rad_to_deg(sk.get_bone_rest(b).basis.get_rotation_quaternion().angle_to(src.get_bone_rest(sb).basis.get_rotation_quaternion())))
		rest_cm = maxf(rest_cm, 100.0 * sk.get_bone_rest(b).origin.distance_to(src.get_bone_rest(sb).origin))
	print("PROBE_REST max_deg ", rest_deg, " max_cm ", rest_cm)
	var bones: Array = []
	for b in sk.get_bone_count():
		bones.append(sk.get_bone_name(b))
	var res := {}
	for clip in ap.get_animation_list():
		var full: Animation = ap.get_animation(clip)
		var game: Animation = full.duplicate(true)
		var stripped: Array = []
		for t in range(game.get_track_count() - 1, -1, -1):
			var bone := String(game.track_get_path(t).get_concatenated_subnames())
			var type := game.track_get_type(t)
			if type == Animation.TYPE_SCALE_3D or (type == Animation.TYPE_POSITION_3D and bone not in ["hips", "root"]):
				stripped.append(("S " if type == Animation.TYPE_SCALE_3D else "P ") + bone)
				game.remove_track(t)
		var maxk := 0
		for t in full.get_track_count():
			maxk = maxi(maxk, full.track_get_key_count(t))
		var n := int(round(full.length * 60.0))
		var rec := {"length": full.length, "max_keys": maxk, "stripped": stripped, "game": [], "full": []}
		for f in n + 1:
			var tt := minf(f / 60.0, full.length)
			rec["game"].append(_pose(sk, game, tt))
			rec["full"].append(_pose(sk, full, tt))
		res[String(clip)] = rec
	var fh := FileAccess.open(out, FileAccess.WRITE)
	fh.store_string(JSON.stringify({"bones": bones, "clips": res}))
	fh.close()
	print("PROBE_X8ALL ", res.size(), " clips")
	quit()


func _pose(sk: Skeleton3D, anim: Animation, t: float) -> Array:
	sk.reset_bone_poses()
	for i in anim.get_track_count():
		var b := sk.find_bone(str(anim.track_get_path(i)).get_slice(":", 1))
		if b < 0:
			continue
		match anim.track_get_type(i):
			Animation.TYPE_ROTATION_3D:
				sk.set_bone_pose_rotation(b, anim.rotation_track_interpolate(i, t))
			Animation.TYPE_POSITION_3D:
				sk.set_bone_pose_position(b, anim.position_track_interpolate(i, t))
			Animation.TYPE_SCALE_3D:
				sk.set_bone_pose_scale(b, anim.scale_track_interpolate(i, t))
	var row: Array = []
	var g := {}
	for b in sk.get_bone_count():
		var o := _fk(sk, b, g).origin
		row.append_array([snappedf(o.x, 0.00001), snappedf(o.y, 0.00001), snappedf(o.z, 0.00001)])
	return row


func _fk(sk: Skeleton3D, b: int, g: Dictionary) -> Transform3D:
	if g.has(b):
		return g[b]
	var local := Transform3D(Basis(sk.get_bone_pose_rotation(b)).scaled(sk.get_bone_pose_scale(b)), sk.get_bone_pose_position(b))
	var p := sk.get_bone_parent(b)
	var r := local if p < 0 else _fk(sk, p, g) * local
	g[b] = r
	return r
