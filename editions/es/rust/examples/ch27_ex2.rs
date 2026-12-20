struct Miembro {
    nombre: String,
    edad: u32,
    tareas: u32,
}

fn main() {
    let mut oskar = Miembro {
        nombre: String::from("Oskar"),
        edad: 12,
        tareas: 25,
    };
    oskar.tareas += 3;
    oskar.nombre.push_str(" Oxidado");
    println!("{}: {} tareas",
        oskar.nombre, oskar.tareas);
}
