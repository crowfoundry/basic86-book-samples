struct Miembro {
    nombre: String,
    edad: u32,
}

fn cumpleanios(miembro: &mut Miembro) {
    miembro.edad += 1;
}

fn main() {
    let mut gus = Miembro {
        nombre: String::from("Gus"),
        edad: 12,
    };
    cumpleanios(&mut gus);
    cumpleanios(&mut gus);
    println!("{} ya tiene {}.", gus.nombre, gus.edad);
}
