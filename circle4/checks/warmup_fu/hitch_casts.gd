extends Node
## First-use hitch check for the boss skills' releases (warmup-fu, 12-25),
## not part of the game. It starts the game the way a player does: main.tscn,
## with this run's flags (--warmup=1 --skip-intro --floor=0), so the warm-up
## runs and then floor 1-1. Once the floor is in and quiet, it casts each of
## the five boss skills that have a later release, one at a time, each for
## the first time. For each it prints the worst frame (real ms) in the 2 s
## after the cast. Then it casts each one again for comparison, prints
## "HITCH DONE" and quits.
## Run: --path <tree> res://tests/hitch_casts.tscn -- --warmup=1 --skip-intro --floor=0

const IDS := ["butchers_fork", "great_seal", "false_halo", "forced_ascension", "eclipse"]
const WINDOW := 2.0

var _last := 0
var _worst := 0.0
var _frames := 0
var _track := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var main: Main = load("res://scenes/main.tscn").instantiate()
	get_tree().root.add_child.call_deferred(main)
	_run(main)


func _process(_delta: float) -> void:
	var now := Time.get_ticks_usec()
	if _track and _last > 0:
		_worst = maxf(_worst, (now - _last) / 1000.0)
		_frames += 1
	_last = now


func _real(s: float) -> void:
	await get_tree().create_timer(s, true, false, true).timeout


func _window() -> Array:
	_worst = 0.0
	_frames = 0
	_last = Time.get_ticks_usec()
	_track = true
	await _real(WINDOW)
	_track = false
	return [_worst, _frames]


func _run(main: Main) -> void:
	var t0 := Time.get_ticks_msec()
	while not (Warmup.booted and is_instance_valid(main.player) and main.player.is_inside_tree() and not main.layout.is_empty() and not get_tree().paused):
		await get_tree().process_frame
		if Time.get_ticks_msec() - t0 > 900000:
			print("HITCH GAVE UP: no floor after 900 s")
			get_tree().quit(1)
			return
	print("HITCH floor in after %.1f s (warm-up %s)" % [(Time.get_ticks_msec() - t0) / 1000.0, "on" if Warmup.enabled() else "off"])
	await _real(4.0)
	for e in get_tree().get_nodes_in_group("enemies"):
		e.queue_free()
	main.player.stats.hp = 99999
	await _real(2.0)
	var steady: Array = await _window()
	print("HITCH steady worst %.1f ms over %d frames" % [steady[0], steady[1]])
	for pass_name in ["first", "again"]:
		for id in IDS:
			main.player.stats.hp = 99999
			main.player.aim_override = main.player.global_position + Vector3(5, 0, 0)
			_worst = 0.0
			_frames = 0
			_last = Time.get_ticks_usec()
			_track = true
			Skills.cast(main.player, ItemFactory.gem(String(id)))
			await _real(WINDOW)
			_track = false
			print("HITCH %s %s worst %.1f ms over %d frames" % [pass_name, id, _worst, _frames])
			await _real(1.5)
	print("HITCH DONE")
	get_tree().quit()
