struct Miembro {
    nombre: String,
    tareas: u32,
}

fn describir(miembro: &Miembro) {
    println!("{} ha resuelto {} tareas.",
        miembro.nombre, miembro.tareas);
}

fn main() {
    let lina = Miembro {
        nombre: String::from("Lina"),
        tareas: 31,
    };
    describir(&lina);
    describir(&lina);
    println!("La ficha sigue en la caja: {}",
        lina.nombre);
}
