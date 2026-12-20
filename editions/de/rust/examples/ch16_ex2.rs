fn main() {
    let temperatur = 17;
    let regnet = true;
    if temperatur < 10 {
        println!("Jacke.");
    } else if regnet && temperatur < 18 {
        println!("Schirm und ein Pulli.");
    } else if regnet {
        println!("Nur der Schirm.");
    } else {
        println!("Einfach los.");
    }
}
