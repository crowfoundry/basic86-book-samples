fn main() {
    let lietus = false;
    let nomoda = true;
    let pastaiga = !lietus && nomoda;
    println!("Pastaiga: {pastaiga}");
    let viens_no = lietus || nomoda;
    println!("Līst vai nomodā: {viens_no}");
}
