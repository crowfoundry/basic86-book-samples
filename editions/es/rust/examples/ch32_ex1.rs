#[derive(Debug, Clone, Copy, PartialEq)]
enum Semaforo {
    Rojo,
    Amarillo,
    Verde,
}

impl Semaforo {
    fn siguiente(self) -> Semaforo {
        match self {
            Semaforo::Rojo => Semaforo::Verde,
            Semaforo::Verde => Semaforo::Amarillo,
            Semaforo::Amarillo => Semaforo::Rojo,
        }
    }
}

fn main() {
    let mut semaforo = Semaforo::Rojo;
    for _ in 0..4 {
        println!("{:?}", semaforo);
        semaforo = semaforo.siguiente();
    }
}
