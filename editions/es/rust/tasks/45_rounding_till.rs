// RETO: La caja que redondea
// PUNTOS: 15
// LIBRO: 36
// OBJETIVO: La panadería no tiene monedas de 1 ni de 2 céntimos, así que su caja
// redondea cada total a los 5 céntimos más cercanos. Termina
// redondear5() y suma lo que se pagó por las cuatro cestas.
// ESPERADO:
// 118 c -> paga 120 c
// 241 c -> paga 240 c
// 99 c -> paga 100 c
// 300 c -> paga 300 c
// Pagado hoy: 760 c
// FIN
fn redondear5(centimos: u32) -> u32 {
    // TODO: redondea a los 5 céntimos más cercanos (2 baja, 3 sube).
    centimos
}

fn main() {
    let cestas: [u32; 4] = [118, 241, 99, 300];
    for total in cestas {
        let a_pagar = redondear5(total);
        println!("{total} c -> paga {a_pagar} c");
    }
    // TODO: suma lo pagado e imprime la última línea.
}
