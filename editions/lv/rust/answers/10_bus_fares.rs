fn main() {
    let pieaugusie = 3;
    let berni = 5;
    let pieauguso_bilete = 120;
    let bernu_bilete = 60;
    let pilns = pieaugusie * pieauguso_bilete
        + berni * bernu_bilete;
    let grupa = (pieaugusie + berni) * 70;
    println!("Parastās biļetes: {pilns} c");
    println!("Grupas biļete: {grupa} c");
    println!("Ietaupījums: {} c", pilns - grupa);
}
