fn main() {
    let vecums = 9;
    let cena = if vecums < 4 {
        0
    } else if vecums < 16 {
        250
    } else if vecums >= 65 {
        300
    } else {
        500
    };
    println!("Vecums {vecums}: {cena} c");
    let vecums2 = 70;
    let cena2 = if vecums2 < 4 { 0 }
        else if vecums2 < 16 { 250 }
        else if vecums2 >= 65 { 300 }
        else { 500 };
    println!("Vecums {vecums2}: {cena2} c");
}
