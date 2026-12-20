fn pievienot_cepumus(bloda: &mut u32, cik: u32) {
    *bloda += cik;
}

fn main() {
    let mut bloda: u32 = 3;
    pievienot_cepumus(&mut bloda, 2);
    pievienot_cepumus(&mut bloda, 4);
    println!("Cepumi bļodā: {bloda}");
}
