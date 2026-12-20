fn etapes(depart: u64) -> u64 {
    let mut n = depart;
    let mut nombre = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        nombre += 1;
    }
    nombre
}

fn main() {
    println!("Depuis 6 : {} étapes", etapes(6));
    println!("Depuis 27 : {} étapes", etapes(27));
}
