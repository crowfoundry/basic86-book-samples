fn main() {
    let cepumi = 2;
    let vajag = 3;
    if cepumi >= vajag {
        println!("Opcijai cepumu pietiek.");
    } else {
        let trukst = vajag - cepumi;
        println!("Nopērc vēl {trukst} cepumus.");
    }
}
