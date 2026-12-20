struct Miembro {
    nombre: String,
    edad: u32,
    tareas: u32,
}

fn main() {
    let laura = Miembro {
        nombre: String::from("Laura"),
        edad: 12,
        tareas: 27,
    };
    println!("{} tiene {} años y lleva {} tareas.",
        laura.nombre, laura.edad, laura.tareas);
}
