fn main() {
    let temperaturas = [3, -1, 5, 8, 6, 11, 2];
    let mut aukstakais = 0;
    let mut siltakais = 0;
    let mut summa = 0;
    for i in 0..temperaturas.len() {
        summa += temperaturas[i];
        if temperaturas[i] < temperaturas[aukstakais] {
            aukstakais = i;
        }
        if temperaturas[i] > temperaturas[siltakais] {
            siltakais = i;
        }
    }
    let videjais = summa / 7;
    println!("Aukstākā: {}. diena, {} °C",
        aukstakais + 1, temperaturas[aukstakais]);
    println!("Siltākā: {}. diena, {} °C",
        siltakais + 1, temperaturas[siltakais]);
    println!("Vidēji: {videjais} °C");
    print!("Dienas, siltākas par vidējo:");
    for i in 0..temperaturas.len() {
        if temperaturas[i] > videjais {
            print!(" {}", i + 1);
        }
    }
    println!();
}
