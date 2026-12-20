struct Parquimetro {
    minutos: u32,
    pagado: u32,
}

impl Parquimetro {
    fn nuevo() -> Parquimetro {
        Parquimetro { minutos: 0, pagado: 0 }
    }

    fn insertar(&mut self, centimos: u32) {
        // 10 céntimos, 6 minutos; 2 horas como mucho
        self.pagado += centimos;
        self.minutos += centimos / 10 * 6;
        if self.minutos > 120 {
            self.minutos = 120;
        }
    }

    fn tictac(&mut self, pasados: u32) {
        if pasados >= self.minutos {
            self.minutos = 0;
        } else {
            self.minutos -= pasados;
        }
    }

    fn minutos_restantes(&self) -> u32 {
        self.minutos
    }

    fn ha_vencido(&self) -> bool {
        self.minutos == 0
    }
}

fn main() {
    let mut parquimetro = Parquimetro::nuevo();
    parquimetro.insertar(50);
    println!("Tras 50 c: {} min",
        parquimetro.minutos);
    parquimetro.tictac(20);
    println!("20 min después: {} min",
        parquimetro.minutos);
    parquimetro.insertar(200);
    println!("Tras 200 c: {} min",
        parquimetro.minutos);
    parquimetro.tictac(100);
    println!("100 min después: {} min",
        parquimetro.minutos);
    parquimetro.tictac(30);
    let quedan = parquimetro.minutos_restantes();
    println!("30 min después: {quedan} min");
    println!("Vencido: {}", parquimetro.ha_vencido());
    println!("Pagado en total: {} c",
        parquimetro.pagado);
}
