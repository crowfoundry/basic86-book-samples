use std::io;

fn main() {
    let mut total = 0;
    for dia in 1..=3 {
        let mut linea = String::new();
        io::stdin().read_line(&mut linea).unwrap();
        let galletas: i32 =
            linea.trim().parse().unwrap();
        println!("Día {dia}: {galletas} galletas");
        total += galletas;
    }
    println!("Total: {total}");
}
