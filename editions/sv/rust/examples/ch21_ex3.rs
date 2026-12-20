fn promenadrapport(
    hund: &str,
    minuter: i32,
    polar: i32,
) {
    println!(
        "{} gick i {} minuter och hittade {} pölar.",
        hund, minuter, polar
    );
}

fn main() {
    promenadrapport("Option", 25, 3);
    promenadrapport("Option", 40, 7);
}
