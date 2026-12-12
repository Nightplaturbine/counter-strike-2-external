"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Triggerbot': 'Counter-Strike 2 entry called Triggerbot. Mark 2ejv.',
    'ESP': 'Preset ESP on the Counter-Strike 2 page. Mark ru2c.',
    'No Recoil': 'Counter-Strike 2 entry called No Recoil.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# e52e-262b
