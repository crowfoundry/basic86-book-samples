enum Semaforo {
    Rosso,
    Giallo,
    Verde,
}

fn main() {
    let semaforo = Semaforo::Giallo;
    match semaforo {
        Semaforo::Rosso => println!("Fermati"),
        Semaforo::Verde => println!("Vai"),
    }
}
