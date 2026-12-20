fn main() {
    let hogsta = 20;
    let mut steg = 0;
    let mut hopp = 0;
    loop {
        steg += 3;
        if steg == 9 {
            println!("Steg 9 är trasigt, hoppa igen");
            continue;
        }
        hopp += 1;
        if steg >= hogsta {
            println!("Toppen nådd på steg {steg}");
            break;
        }
        println!("Hopp {hopp}: steg {steg}");
    }
    println!("{hopp} hopp");
}
