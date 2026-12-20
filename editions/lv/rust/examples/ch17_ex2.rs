fn main() {
    let mut diena = 1;
    let mut cepumi = 10;
    while cepumi >= 3 {
        cepumi -= 3;
        println!("{diena}. diena: palika {cepumi}");
        diena += 1;
    }
}
