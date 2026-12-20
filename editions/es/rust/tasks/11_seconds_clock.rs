// RETO: El reloj de segundos
// PUNTOS: 20
// LIBRO: 12
// OBJETIVO: Convierte 100000 segundos en días, horas, minutos y segundos usando
// solo / y %.
// ESPERADO:
// 100000 segundos equivalen a
// 1 d, 3 h, 46 min y 40 s
// FIN
fn main() {
    let total = 100000;
    let dias = total / 86400;
    // TODO: las horas, los minutos y los segundos que sobran.
    println!("{total} segundos equivalen a");
    println!("{dias} d");
}
