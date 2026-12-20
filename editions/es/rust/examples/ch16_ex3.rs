fn main() {
    let llueve = true;
    let dormido = false;
    let correa_en_boca = true;
    let paseo =
        (!llueve && !dormido) || correa_en_boca;
    println!("Paseo: {paseo}");
}
