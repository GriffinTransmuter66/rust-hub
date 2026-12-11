"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Auto Loot': 'Rust entry called Auto Loot.',
    'ESP': 'Rust entry called ESP.',
    'Recoil Notes': 'Rust entry called Recoil Notes.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# vcjm-b301
