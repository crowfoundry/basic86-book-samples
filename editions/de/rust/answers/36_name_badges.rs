fn abzeichen(name: String) -> String {
    let mut karte = String::from("*** ");
    karte.push_str(&name);
    karte.push_str(" ***");
    karte
}

fn main() {
    let erster = String::from("Laura");
    let zweiter = String::from("Oskar");
    let karte1 = abzeichen(erster.clone());
    let karte2 = abzeichen(zweiter);
    println!("{karte1}");
    println!("{karte2}");
    println!("Lauras Name ist noch da: {erster}");
    let verwahrt = karte2;
    println!("Verwahrt vom Club: {verwahrt}");
}
