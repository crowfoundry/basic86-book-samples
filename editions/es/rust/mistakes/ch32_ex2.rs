enum Semaforo {
    Rojo,
    Amarillo,
    Verde,
}

fn main() {
    let semaforo = Semaforo::Amarillo;
    match semaforo {
        Semaforo::Rojo => println!("Para"),
        Semaforo::Verde => println!("Pasa"),
    }
}
