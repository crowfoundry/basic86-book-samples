fn main() {
    let llueve = false;
    let despierto = true;
    let paseo = !llueve && despierto;
    println!("Paseo: {paseo}");
    let alguno = llueve || despierto;
    println!("Llueve o está despierto: {alguno}");
}
