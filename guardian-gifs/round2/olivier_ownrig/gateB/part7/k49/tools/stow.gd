extends Node
# k49 scratch (not committed): where the game puts the stowed Balance vs hand.l during olivier_ledger
func _ready() -> void:
	call_deferred("_run")
func _run() -> void:
	await get_tree().process_frame
	var e: Dictionary = MobModels.entry("olivier")
	var m := CharacterModel.new()
	add_child(m)
	m.setup(String(e.glb))
	GuardianClips.add_to(m, "olivier")
	var held: Array = MobModels.hold(m, e)
	var sk: Skeleton3D = m.skeleton
	for spec in OS.get_environment("STOW_AT").split(",", false):
		var p := spec.split("@")
		m.anim.play(p[0], 0.0)
		m.anim.seek(float(p[1]), true)
		m.anim.speed_scale = 0.0
		for i in 8:
			await get_tree().process_frame
		m.anim.seek(float(p[1]), true)
		for i in 3:
			await get_tree().process_frame
		var hs: String = p[2]
		for fb in ["index_1", "index_2", "index_3", "middle_3", "pinky_3", "thumb_3"]:
			var fi := sk.find_bone(fb + "." + hs)
			var hh := sk.find_bone("hand." + hs)
			if fi >= 0:
				print("STOWF %s %s %s" % [p[0], fb, (sk.get_bone_global_pose(hh).affine_inverse() * sk.get_bone_global_pose(fi)).origin])
		var hi := sk.find_bone("hand." + hs)
		var ht: Transform3D = sk.global_transform * sk.get_bone_global_pose(hi)
		for h in held:
			var hn := h as Node3D
			if not String(hn.scene_file_path).contains("balance"):
				continue
			var gt := hn.global_transform
			var rel := ht.affine_inverse() * gt
			var par := hn.get_parent()
			var ba: Node = par
			while ba != null and not (ba is BoneAttachment3D):
				ba = ba.get_parent()
			var bb := sk.find_children("*", "Skeleton3D", true, false)
			print("STOW %s %s parent=%s ba=%s org_in_hand=%s poleY_in_hand=%s" % [p[0], p[1], par.name, (ba as BoneAttachment3D).bone_name if ba else "-", rel.origin, rel.basis.y.normalized()])
			for c in hn.find_children("*", "Skeleton3D", true, false):
				var bsk := c as Skeleton3D
				var bi := bsk.find_bone("balance")
				if bi >= 0:
					var bt := ht.affine_inverse() * bsk.global_transform * bsk.get_bone_global_pose(bi)
					print("STOW   balance bone in hand: org=%s y=%s" % [bt.origin, bt.basis.y.normalized()])
			for c in hn.find_children("*", "MeshInstance3D", true, false):
				var mt := ht.affine_inverse() * (c as MeshInstance3D).global_transform
				print("STOW   mesh %s in hand: org=%s y=%s" % [c.name, mt.origin, mt.basis.y])
	get_tree().quit()
