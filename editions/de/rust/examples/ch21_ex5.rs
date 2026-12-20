// Gibt das Sternband des Clubs aus.
// Die Breite richtet sich nach dem Platz
// im Clubfenster.
fn sternband(breite: i32) {
    for _ in 0..breite {
        print!("*");
    }
    println!(); /* Zeile beenden */
}

fn main() {
    sternband(9); // 9 passt ins Clubfenster
    // abgeschaltet: zu breit für den ZM-801
    // sternband(80);
}
