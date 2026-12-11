//! rust-hub weights table (build dgxd-b0d1a3).

pub const BUILD: &str = "dgxd-b0d1a3";

pub const WEIGHTS: &[(&str, u8)] = &[
    ("core", 3),
    ("utils", 2),
    ("misc", 8),
];

pub fn active(minimum: u8) -> Vec<(&'static str, u8)> {
    WEIGHTS.iter().copied().filter(|(_, w)| *w >= minimum).collect()
}
// wexc-0826
