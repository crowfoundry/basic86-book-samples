fn main() {
    let lietus = true;
    let vejains = false;
    let temperatura = 6;
    let opcija_nomoda = true;
    if !opcija_nomoda {
        println!("Lai guļ.");
    } else if lietus && vejains {
        println!("Īsa pastaiga apkārt kvartālam.");
    } else if lietus || temperatura < 5 {
        println!(
            "Pastaiga ar lietussargu un mēteli."
        );
    } else {
        println!("Gara pastaiga līdz parkam.");
    }
    let laba_diena =
        !lietus && !vejains && temperatura >= 10;
    println!("Laba diena pludmalei: {laba_diena}");
}
