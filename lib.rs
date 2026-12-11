//! rust-hub weights table (build dgxd-b0d1a3).

pub const BUILD: &str = "dgxd-b0d1a3";

pub const WEIGHTS: &[(&str, u8)] = &[
    ("core", 5),
    ("utils", 1),
    ("misc", 1),
];

pub fn active(minimum: u8) -> Vec<(&'static str, u8)> {
    WEIGHTS.iter().copied().filter(|(_, w)| *w >= minimum).collect()
}
// vg4u-d1ed
