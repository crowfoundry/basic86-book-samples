fn jarras_necesarias(vasos: i32,
    vasos_por_jarra: i32) -> i32 {
    // redondea hacia arriba: una jarra a medias
    // también hay que prepararla
    (vasos + vasos_por_jarra - 1) / vasos_por_jarra
}

fn main() {
    let anio_pasado = 42;
    let este_anio = anio_pasado + anio_pasado / 4;
    println!("Vasos previstos: {este_anio}");
    println!("Jarras que preparar: {}",
        jarras_necesarias(este_anio, 8));
}
