fn main() {
    let mut cepumi = 10;
    let dienas_deva = 3;
    let mut diena = 1;
    while cepumi >= dienas_deva {
        cepumi -= dienas_deva;
        println!(
            "{diena}. diena: paciņā vēl {cepumi}"
        );
        diena += 1;
    }
    println!(
        "Brīvdienām Opcijai paliek cepumi: {}.",
        cepumi
    );
}
