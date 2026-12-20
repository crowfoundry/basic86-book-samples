fn main() {
    let regnet = true;
    let schlaeft = false;
    let leine_im_maul = true;
    let gassi =
        (!regnet && !schlaeft) || leine_im_maul;
    println!("Gassi: {gassi}");
}
