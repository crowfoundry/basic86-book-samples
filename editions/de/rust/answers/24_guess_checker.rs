fn pruefen(versuch: i32, geheimzahl: i32) {
    if versuch < geheimzahl {
        println!("{versuch}: zu niedrig");
    } else if versuch > geheimzahl {
        println!("{versuch}: zu hoch");
    } else {
        println!("{versuch}: richtig!");
    }
}

fn main() {
    let geheimzahl = 43;
    pruefen(50, geheimzahl);
    pruefen(25, geheimzahl);
    pruefen(37, geheimzahl);
    pruefen(44, geheimzahl);
    pruefen(43, geheimzahl);
}
