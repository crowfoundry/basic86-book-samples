use std::io;

fn main() {
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).unwrap();
    let recuento: u32 = linea.trim().parse().unwrap();
    let mut total = 0;
    let mut mas_caro = 0;
    for articulo in 1..=recuento {
        let mut linea_precios = String::new();
        io::stdin()
            .read_line(&mut linea_precios)
            .unwrap();
        let precio: u32 =
            linea_precios.trim().parse().unwrap();
        println!("Artículo {articulo}: {precio} c");
        total += precio;
        if precio > mas_caro {
            mas_caro = precio;
        }
    }
    println!("Total: {total} c");
    println!("El más caro: {mas_caro} c");
    println!("Promedio: {} c", total / recuento);
}
