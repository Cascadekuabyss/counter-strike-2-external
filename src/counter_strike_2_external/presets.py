"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Triggerbot': 'Counter-Strike 2 entry called Triggerbot.',
    'ESP': 'Counter-Strike 2 entry called ESP.',
    'Radar': 'Counter-Strike 2 entry called Radar.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# e52e-262b
