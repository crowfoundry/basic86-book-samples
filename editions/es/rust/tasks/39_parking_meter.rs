// RETO: El parquímetro
// PUNTOS: 25
// LIBRO: 31
// OBJETIVO: Termina los métodos de Parquimetro: cada 10 céntimos compran 6 minutos
// (nunca más de 120 en el parquímetro), tictac() deja pasar el tiempo
// sin bajar de cero y ha_vencido() dice si se acabó el tiempo. Haz la
// mañana en main.
// ESPERADO:
// Tras 50 c: 30 min
// 20 min después: 10 min
// Tras 200 c: 120 min
// 100 min después: 20 min
// 30 min después: 0 min
// Vencido: true
// Pagado en total: 250 c
// FIN
struct Parquimetro {
    minutos: u32,
    pagado: u32,
}

impl Parquimetro {
    fn nuevo() -> Parquimetro {
        Parquimetro { minutos: 0, pagado: 0 }
    }

    fn insertar(&mut self, centimos: u32) {
        self.pagado += centimos;
        // TODO: compra minutos, como mucho 120 en el parquímetro.
    }

    // TODO: tictac(&mut self, pasados), minutos_restantes(&self), ha_vencido(&self)
}

fn main() {
    let mut parquimetro = Parquimetro::nuevo();
    parquimetro.insertar(50);
    // TODO: tictac 20, inserta 200, tictac 100, tictac 30, imprimiendo después de cada uno.
    println!("Pagado en total: {} c", parquimetro.pagado);
}
