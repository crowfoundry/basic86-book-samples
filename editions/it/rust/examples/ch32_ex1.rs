#[derive(Debug, Clone, Copy, PartialEq)]
enum Semaforo {
    Rosso,
    Giallo,
    Verde,
}

impl Semaforo {
    fn prossimo(self) -> Semaforo {
        match self {
            Semaforo::Rosso => Semaforo::Verde,
            Semaforo::Verde => Semaforo::Giallo,
            Semaforo::Giallo => Semaforo::Rosso,
        }
    }
}

fn main() {
    let mut semaforo = Semaforo::Rosso;
    for _ in 0..4 {
        println!("{:?}", semaforo);
        semaforo = semaforo.prossimo();
    }
}
