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

fn main() {
    let marcas: Vec<u32> = vec![41, 47, 52, 38];
    println!("Total: {}", total(&marcas));
    println!("Mejor: {}", mejor(&marcas));
    println!("Carreras: {}", marcas.len());
}
