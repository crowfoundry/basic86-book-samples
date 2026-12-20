fn precio_centimos(vasos: i32) -> i32 {
    let mut precio = vasos * 60;
    if vasos >= 4 {
        precio -= 30;
    }
    precio
}

fn main() {
    println!("Vasos Precio");
    for vasos in 1..=6 {
        let p = precio_centimos(vasos);
        let centimos = p % 100;
        if centimos < 10 {
            println!("{vasos}     {},0{} EUR",
                p / 100, centimos);
        } else {
            println!("{vasos}     {},{} EUR",
                p / 100, centimos);
        }
    }
}
