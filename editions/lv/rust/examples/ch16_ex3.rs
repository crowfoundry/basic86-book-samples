fn main() {
    let lietus = true;
    let aizmigusi = false;
    let pavada_zobos = true;
    let pastaiga =
        (!lietus && !aizmigusi) || pavada_zobos;
    println!("Pastaiga: {pastaiga}");
}
