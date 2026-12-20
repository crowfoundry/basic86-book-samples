fn resoconto(
    cane: &str, minuti: i32, pozzanghere: i32
) {
    println!(
        "{} in {} minuti ha trovato {} pozzanghere.",
        cane, minuti, pozzanghere
    );
}

fn main() {
    resoconto("Option", 25, 3);
    resoconto("Option", 40, 7);
}
