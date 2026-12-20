fn total(marcas: &Vec<u32>) -> u32 {
    let mut suma = 0;
    for s in marcas {
        suma += *s;
    }
    suma
}

fn mejor(marcas: &Vec<u32>) -> u32 {
    let mut tope = 0;
    for s in marcas {
        if *s > tope {
            tope = *s;
        }
    }
    tope
}

fn contar_mayores(
    marcas: &Vec<u32>,
    limite: u32,
) -> u32 {
    let mut recuento = 0;
    for s in marcas {
        if *s > limite {
            recuento += 1;
        }
    }
    recuento
}

fn main() {
    let marcas: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    println!("Total: {}", total(&marcas));
    println!("Mejor: {}", mejor(&marcas));
    println!("Más de 60: {}",
        contar_mayores(&marcas, 60));
    println!("Más de 65: {}",
        contar_mayores(&marcas, 65));
    println!("Marcas guardadas: {}", marcas.len());
}
