"""Same run as: inspect-robots run --task cubepick-reach --policy scripted --embodiment cubepick"""

from inspect_robots import eval

logs = eval(
    task="cubepick-reach",      # a registered Task (name -> definition)
    policy="scripted",          # a registered Policy (the brain)
    embodiment="cubepick",      # a registered Embodiment (body + world)
    log_dir="logs",
    seed=0,
)

for log in logs:
    for sample in log.samples:
        print(sample.scene_id, sample.status, sample.reduced)
