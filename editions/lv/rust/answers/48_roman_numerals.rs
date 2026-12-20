fn izvadit_dalu(
    vertiba: u32,
    vieniba: u32,
    simbols: &str,
) -> u32 {
    let mut atlicis = vertiba;
    while atlicis >= vieniba {
        print!("{simbols}");
        atlicis -= vieniba;
    }
    atlicis
}

fn romiesu(n: u32) {
    let mut atlicis = n;
    atlicis = izvadit_dalu(atlicis, 10, "X");
    atlicis = izvadit_dalu(atlicis, 9, "IX");
    atlicis = izvadit_dalu(atlicis, 5, "V");
    atlicis = izvadit_dalu(atlicis, 4, "IV");
    izvadit_dalu(atlicis, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romiesu(n);
        println!();
    }
}
