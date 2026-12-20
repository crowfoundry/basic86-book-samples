// RETO: El marcador
// PUNTOS: 20
// LIBRO: 29
// OBJETIVO: Escribe total(), mejor() y contar_mayores() de forma que cada una tome
// prestadas las marcas con & en vez de quedárselas. Imprime el total, la
// mejor, cuántas pasan de 60 y de 65, y al final cuántas marcas se
// guardan.
// ESPERADO:
// Total: 431
// Mejor: 72
// Más de 60: 4
// Más de 65: 3
// Marcas guardadas: 7
// FIN
fn total(marcas: &Vec<u32>) -> u32 {
    let mut suma = 0;
    for s in marcas {
        suma += *s;
    }
    suma
}

// TODO: mejor(marcas) y contar_mayores(marcas, limite), las dos tomando prestado.

fn main() {
    let marcas: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Total: {}", total(&marcas));
    println!("Marcas guardadas: {}", marcas.len());
}
