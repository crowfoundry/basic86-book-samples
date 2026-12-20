use std::io;

fn main() {
    let mut textrad = String::new();
    io::stdin().read_line(&mut textrad).unwrap();
    let antal: u32 = textrad.trim().parse().unwrap();
    let mut totalt = 0;
    let mut dyrast = 0;
    for vara in 1..=antal {
        let mut prisrad = String::new();
        io::stdin()
            .read_line(&mut prisrad)
            .unwrap();
        let pris: u32 =
            prisrad.trim().parse().unwrap();
        println!("Vara {vara}: {pris} c");
        totalt += pris;
        if pris > dyrast {
            dyrast = pris;
        }
    }
    println!("Totalt: {totalt} c");
    println!("Dyrast: {dyrast} c");
    println!("Medelpris: {} c", totalt / antal);
}
