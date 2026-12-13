extends SceneTree
# guardian_lessons 20: the in-game bone/prop probe (Olivier k42). Builds him as the game does (CharacterModel +
# GuardianClips.add_to = RigClips.retarget + MobModels.hold), seeks every clip at sampled frames and writes the
# skeleton-space pose of the probed bones and each held prop's pose relative to its slot bone.
const BONES := ["hand.l", "hand.r", "handslot.l", "handslot.r", "wing.l", "wing.r", "wing_hand.l", "wing_hand.r", "lowerarm.l", "lowerarm.r"]
func _initialize() -> void:
	call_deferred("_run")
func _run() -> void:
	await process_frame
	var out_path: String = OS.get_environment("PROBE_OUT")
	var step: int = int(OS.get_environment("PROBE_STEP")) if OS.get_environment("PROBE_STEP") != "" else 6
	var e: Dictionary = MobModels.entry("olivier")
	var holder := Node3D.new()
	root.add_child(holder)
	var m := CharacterModel.new()
	holder.add_child(m)
	m.setup(String(e.glb))
	GuardianClips.add_to(m, "olivier")
	var held: Array = MobModels.hold(m, e)
	await process_frame
	var sk: Skeleton3D = null
	for s in m.find_children("*", "Skeleton3D", true, false):
		if (s as Skeleton3D).find_bone("handslot.r") >= 0:
			sk = s
			break
	var f := FileAccess.open(out_path, FileAccess.WRITE)
	m.anim.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
	for an in m.anim.get_animation_list():
		if not String(an).begins_with("olivier_") and not String(an).contains("/olivier_"):
			continue
		var a: Animation = m.anim.get_animation(an)
		var n: int = int(round(a.length * 60.0))
		m.anim.play(an)
		for fr in range(0, n + 1, step):
			m.anim.seek(fr / 60.0, true)
			m.anim.advance(0.0)
			var row := {"clip": String(an), "f": fr, "b": {}, "p": {}}
			for b in BONES:
				var i := sk.find_bone(b)
				if i < 0:
					continue
				var t := sk.get_bone_global_pose(i)
				var q := t.basis.get_rotation_quaternion()
				row["b"][b] = [t.origin.x, t.origin.y, t.origin.z, q.x, q.y, q.z, q.w]
			for h in held:
				var hn := h as Node3D
				if hn == null or not hn.is_inside_tree():
					continue
				var rel: Transform3D = (sk.global_transform).affine_inverse() * hn.global_transform
				var q2 := rel.basis.get_rotation_quaternion()
				row["p"][String(hn.scene_file_path).get_file() + "@" + String(hn.get_parent().name)] = [rel.origin.x, rel.origin.y, rel.origin.z, q2.x, q2.y, q2.z, q2.w, hn.is_visible_in_tree()]
			f.store_line(JSON.stringify(row))
	f.close()
	print("PROBE_DONE")
	quit()
