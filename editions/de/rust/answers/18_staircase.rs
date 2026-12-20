fn main() {
    let hoechster = 20;
    let mut schritt = 0;
    let mut spruenge = 0;
    loop {
        schritt += 3;
        if schritt == 9 {
            println!("Stufe 9 ist kaputt, weiter!");
            continue;
        }
        spruenge += 1;
        if schritt >= hoechster {
            println!("Ganz oben auf Stufe {schritt}");
            break;
        }
        println!("Sprung {spruenge}: Stufe {schritt}");
    }
    println!("{spruenge} Sprünge");
}
