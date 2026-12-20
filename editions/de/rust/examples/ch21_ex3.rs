fn gassi_bericht(
    hund: &str,
    minuten: i32,
    pfuetzen: i32,
) {
    println!(
        "{} lief {} Minuten und fand {} Pfützen.",
        hund, minuten, pfuetzen
    );
}

fn main() {
    gassi_bericht("Option", 25, 3);
    gassi_bericht("Option", 40, 7);
}
