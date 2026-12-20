struct Participante {
    nombre: String,
    marcas: Vec<u32>,
}

fn main() {
    let mut lina = Participante {
        nombre: String::from("Lina"),
        marcas: Vec::new(),
    };
    lina.marcas.push(41);
    lina.marcas.push(47);
    lina.marcas.push(52);
    let mut mejor = 0;
    for i in 0..lina.marcas.len() {
        if lina.marcas[i] > mejor {
            mejor = lina.marcas[i];
        }
    }
    println!(
        "{}: {} rondas. Mejor: {} palabras/min.",
        lina.nombre, lina.marcas.len(), mejor
    );
}
