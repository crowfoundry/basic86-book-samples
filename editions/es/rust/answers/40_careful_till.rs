use std::io;

fn mas_caro(precios: &Vec<u32>) -> Option<u32> {
    if precios.is_empty() {
        return None;
    }
    let mut tope = precios[0];
    for p in precios {
        if *p > tope {
            tope = *p;
        }
    }
    Some(tope)
}

fn main() {
    let mut precios: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut linea = String::new();
        io::stdin().read_line(&mut linea).unwrap();
        match linea.trim().parse::<u32>() {
            Ok(p) => precios.push(p),
            Err(e) => {
                let malo = linea.trim();
                print!("Línea {n}: \"{malo}\" ");
                println!("no es un precio ({e})");
            }
        }
    }
    let mut total = 0;
    for p in &precios {
        total += *p;
    }
    let recuento = precios.len();
    println!("{recuento} precios, total {total} c");
    match mas_caro(&precios) {
        Some(p) => println!("El más caro: {p} c"),
        None => println!("No hay ningún precio"),
    }
}
