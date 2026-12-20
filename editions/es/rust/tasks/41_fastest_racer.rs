// RETO: La carrera de mecanografía
// PUNTOS: 25
// LIBRO: 33
// OBJETIVO: Cuatro miembros del club escriben palabras con el teclado. Cada ronda
// dura un minuto y se cuentan las palabras tecleadas en ese minuto.
// Escribe mas_rapido<'a>(a, b) -> &'a Participante para elegir a quien
// haya tecleado más palabras en tres rondas. Si empatan, elige al
// primero. Juega dos semifinales y una final. Muestra cada ganador y su
// total.
// ESPERADO:
// Semifinal 1: Gus (143)
// Semifinal 2: Pía (144)
// Gana la final: Pía con 144 palabras
// FIN
struct Participante {
    nombre: String,
    marcas: Vec<u32>,
}

fn total(participante: &Participante) -> u32 {
    let mut suma = 0;
    for s in &participante.marcas {
        suma += *s;
    }
    suma
}

// TODO: fn mas_rapido<'a>(a: &'a Participante, b: &'a Participante) -> &'a Participante

fn main() {
    let lina = Participante { nombre: String::from("Lina"), marcas: vec![41, 47, 52] };
    let gus = Participante { nombre: String::from("Gus"), marcas: vec![50, 44, 49] };
    let pia = Participante { nombre: String::from("Pía"), marcas: vec![38, 55, 51] };
    let benny = Participante { nombre: String::from("Benny"), marcas: vec![60, 30, 45] };
    println!("{} {} {} {}", total(&lina), total(&gus), total(&pia), total(&benny));
    println!("{} {} {} {}", lina.nombre, gus.nombre, pia.nombre, benny.nombre);
}
