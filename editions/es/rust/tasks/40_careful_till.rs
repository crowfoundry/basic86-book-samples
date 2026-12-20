// RETO: La caja cuidadosa
// PUNTOS: 30
// LIBRO: 32
// OBJETIVO: Lee seis líneas. Convierte cada una con parse::<u32>() y match: añade
// los precios buenos a un Vec y avisa de las líneas malas con su motivo.
// Luego imprime cuántos hay y el total, y el precio más caro con una
// función que devuelve Option<u32>. EVALUAR trae su propia entrada.
// ENTRADA:
// 120
// 8O
// 240
//
// -5
// 99
// FIN
// ESPERADO:
// Línea 2: "8O" no es un precio (invalid digit found in string)
// Línea 4: "" no es un precio (cannot parse integer from empty string)
// Línea 5: "-5" no es un precio (invalid digit found in string)
// 3 precios, total 459 c
// El más caro: 240 c
// FIN
use std::io;

// TODO: fn mas_caro(precios: &Vec<u32>) -> Option<u32>

fn main() {
    let mut precios: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut linea = String::new();
        io::stdin().read_line(&mut linea).unwrap();
        let p: u32 = linea.trim().parse().unwrap(); // TODO: usa match en vez de unwrap
        println!("Línea {n}: {p}");
        precios.push(p);
    }
    println!("{} precios", precios.len());
}
