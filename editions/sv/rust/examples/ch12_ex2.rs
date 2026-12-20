fn main() {
    let cent = 1330;
    let euro = cent / 100;
    let resten = cent % 100;
    println!("{} cent är {} euro och {} cent.",
        cent, euro, resten);
}
