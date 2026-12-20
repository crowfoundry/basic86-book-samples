fn main() {
    let cent = 1330;
    let euro = cent / 100;
    let rest = cent % 100;
    println!("{} Cent sind {} Euro und {} Cent.",
        cent, euro, rest);
}
