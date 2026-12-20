struct Miembro {
    nombre: String,
    edad: u32,
    tareas: u32,
}

fn cumpleanios(miembro: Miembro) -> Miembro {
    let mut ficha = miembro;
    ficha.edad += 1;
    ficha
}

fn main() {
    let gus = Miembro {
        nombre: String::from("Gus"),
        edad: 12,
        tareas: 9,
    };
    let gus = cumpleanios(gus);
    print!("¡Feliz cumpleaños, {}! ", gus.nombre);
    println!("Ya tienes {}, con {} tareas resueltas.",
        gus.edad, gus.tareas);
}
