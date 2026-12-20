fn cepumi_dienai(diena: i32) -> i32 {
    if diena == 6 || diena == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut nedela = 0;
    for diena in 1..=7 {
        nedela += cepumi_dienai(diena);
    }
    println!("Cepumi vienā nedēļā: {nedela}");
}
