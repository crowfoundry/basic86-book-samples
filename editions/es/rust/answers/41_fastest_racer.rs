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

fn mas_rapido<'a>(
    a: &'a Participante,
    b: &'a Participante,
) -> &'a Participante {
    if total(a) >= total(b) { a } else { b }
}

fn main() {
    let lina = Participante {
        nombre: String::from("Lina"),
        marcas: vec![41, 47, 52],
    };
    let gus = Participante {
        nombre: String::from("Gus"),
        marcas: vec![50, 44, 49],
    };
    let pia = Participante {
        nombre: String::from("Pía"),
        marcas: vec![38, 55, 51],
    };
    let benny = Participante {
        nombre: String::from("Benny"),
        marcas: vec![60, 30, 45],
    };
    let primero = mas_rapido(&lina, &gus);
    let segundo = mas_rapido(&pia, &benny);
    println!("Semifinal 1: {} ({})",
        primero.nombre, total(primero));
    println!("Semifinal 2: {} ({})",
        segundo.nombre, total(segundo));
    let campeon = mas_rapido(primero, segundo);
    println!("Gana la final: {} con {} palabras",
        campeon.nombre, total(campeon));
}
