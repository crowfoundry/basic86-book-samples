struct Cuenco {
    galletas: u32,
    tamano: u32,
}

impl Cuenco {
    fn nuevo(tamano: u32) -> Cuenco {
        Cuenco { galletas: 0, tamano }
    }

    fn esta_lleno(&self) -> bool {
        self.galletas == self.tamano
    }

    fn agregar(&mut self, n: u32) {
        self.galletas += n;
        if self.galletas > self.tamano {
            self.galletas = self.tamano;
        }
    }
}

fn main() {
    let mut cuenco = Cuenco::nuevo(5);
    cuenco.agregar(3);
    let lleno = cuenco.esta_lleno();
    let hay = cuenco.galletas;
    println!("Hay {hay}, lleno: {lleno}");
    cuenco.agregar(4);
    let lleno = cuenco.esta_lleno();
    let hay = cuenco.galletas;
    println!("Hay {hay}, lleno: {lleno}");
}
